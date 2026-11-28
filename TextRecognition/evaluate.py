import base64
import collections
import json
import sys
import warnings
from pathlib import Path
from typing import Any, Union, Tuple, Dict

import numpy
import pandas as pd
from mmif import AnnotationTypes, DocumentTypes, Mmif
from mmif.utils import timeunit_helper as tuh

from common import ClamsAAPBEvaluationTask
from common.helpers import find_range_index
from common.metrics import cer, picer_counts


class TextRecognitionEvaluator(ClamsAAPBEvaluationTask):
    """
    Evaluating Text Recognition (a.k.a OCR) results, in one of two modes.

    `verbatim` mode compares the verbatim transcription of each gold frame
    (`text-transcript` in the gold data) with the predicted text, using CER
    (Character Error Rate). CER tells "how many edits" it takes to correct
    the predicted text into the gold text, divided by the length of the
    gold text. Note that

    1. For CER, the lower the value, the better the performance.
    1. CER can be more than 100%, when the prediction is much longer than
       the gold text.

    `keyed` mode (a.k.a keyed information extraction, KIE) compares the
    structured reading of each gold frame (the `keyed-information`
    dictionary in the gold data) with a predicted JSON dictionary, using
    permutation invariant CER (piCER, see
    https://github.com/clamsproject/aapb-evaluations/issues/51). For each
    key in either dictionary, values are lists of strings (a single string
    is a list of one), and gold and predicted items are paired 1:1 so that
    the total number of edits is minimal; unpaired gold items count as
    deletions and unpaired predicted items as insertions. A key counts as
    found when both sides have a non-empty value, which gives key-level
    precision and recall. piCER of a key is the total number of edits
    divided by the total gold length over all frames where the gold has
    that key (micro average); the `*` key pools all keys.

    For each GUID, the results list the number of gold frames, predicted
    frames, and gold frames matched by a prediction, with a status: `ok`,
    `no-match` (no prediction matched any gold frame; often a sign that the
    predictions come from other frames than the gold, e.g., from another
    frame sampling), or `read-error` (the prediction MMIF could not be
    read). A gold frame without a matching prediction counts as missed: as
    an empty prediction (CER 100%) in `verbatim` mode, and with all its gold
    keys missed in `keyed` mode. Scores are left empty only for
    `read-error` GUIDs. In `verbatim` mode, the average is taken over the
    other GUIDs; in `keyed` mode, the `TOTAL` rows pool their counts.

    A prediction (or, in `keyed` mode, a predicted value) that is empty or
    a common "no text" marker (e.g., `NONE`, `N/A`) is scored as empty,
    that is, as 100% error against a non-empty gold text.

    Otherwise predictions are scored as written: deviations from the
    expected output format, such as markdown code fences around a
    transcription or around a JSON dictionary, count as errors.

    General information on TR evaluation can be found https://en.wikipedia.org/wiki/Optical_character_recognition#Accuracy
    And more details on the edit distance (Levenshtein algorithm) can be found https://en.wikipedia.org/wiki/Levenshtein_distance
    """
    TIMING_MS_THRESHOLD = 10  # threshold for matching gold and pred time points, in milliseconds
    # prediction texts read as "no text", compared after stripping
    # whitespace and trailing periods, case-insensitively
    NO_TEXT_MARKERS = frozenset({'', 'NONE', 'NULL', 'N/A', 'NA', 'NO TEXT',
                                 '-'})
    # evaluation mode -> gold data column
    GOLD_COLUMNS = {'verbatim': 'text-transcript',
                    'keyed': 'keyed-information'}

    def __init__(self, batchname: str, mode: str = 'verbatim', **kwargs):

        if mode not in self.GOLD_COLUMNS:
            raise ValueError(f'unknown mode: {mode}')
        self._mode = mode
        super().__init__(batchname, **kwargs)
        self._eval_config = {'mode': mode}
        # guid -> (gold frames, predicted frames, matched gold frames)
        self._frame_counts = {}
        self._source_images_loc = kwargs.get('source_images_loc')
        if self._source_images_loc is not None:
            self._source_image_timestamps = collections.defaultdict(dict)
            for source_image in Path(self._source_images_loc).glob('*.jpg'):
                # source image files are named as <guid>_<totalms>_<targetms>_<foundms>.jpg
                parts = source_image.stem.split('_')
                if len(parts) < 3:
                    continue
                self._source_image_timestamps[parts[0]][int(parts[2])] = source_image.name
        if self._do_sbs:
            # empty dataframe for side-by-side comparison
            self._sbs = pd.DataFrame(
                columns=['guid', 'at', 'gold', 'pred', 'cased_cer', 'uncased_cer']
            )
            if self._source_images_loc:
                # add source image column
                self._sbs['source_image'] = None

    def _read_gold(self, gold_file: Union[str, Path], **kwargs) -> Dict[Tuple[int, int], str]:
        """
        To handle both timepoint-wise gold annotations (transcribed-X series) and 
        timeframe-wise gold annotations (newshour-chyron) 
        this will read csv data and 
        
        :return: a dict from (start, end) tuple to text, where start (inclusive) and end (exclusive) are in milliseconds. For timepoint-wise annotation (with `at` column in the gold data), start will be the `at` value, end will be `at`+1. 
        
        """
        df = self._get_gold_data(gold_file)
        col = self.GOLD_COLUMNS[self._mode]
        if self._mode == 'verbatim':
            # then "un"-escape newlines
            df[col] = df[col].apply(lambda x: x.replace('\\n', '\n'))
        return {(row['start'], row['end']): row[col]
                for _, row in df.iterrows()}

    @staticmethod
    def _get_gold_data(gold_file: Union[str, Path]) -> pd.DataFrame:
        """
        Reads csv data from timepoint-/timeframe-wise gold annotation file and

        :return: a pandas.DataFrame containing gold data where start (inclusive) and end (exclusive) are in milliseconds.

        """
        if str(gold_file).endswith('.csv'):
            df = pd.read_csv(gold_file)
        elif str(gold_file).endswith('.json'):
            df = pd.read_json(gold_file)
        # if `at` column? timepoint annotation
        if 'at' in df.columns:
            # rename to start
            df = df.rename(columns={'at': 'start'})
            # convert value to ms using tuh.convert
            df['start'] = df['start'].apply(lambda x: tuh.convert(x, 'iso', 'milliseconds', 1))
            # add end column, value is start + 1
            df['end'] = df['start'] + 1
        elif 'start' in df.columns and 'end' in df.columns:
            df['start'] = df['start'].apply(lambda x: tuh.convert(x, 'iso', 'milliseconds', 1))
            df['end'] = df['end'].apply(lambda x: tuh.convert(x, 'iso', 'milliseconds', 1))
        else:
            raise ValueError(f"Gold file {gold_file} must have either 'at' column or 'start' and 'end' columns.")

        return df

    def _read_pred(self, pred_file: Union[str, Path], gold, **kwargs) -> Any:
        """
        Assuming a video OCR scenario where
        1. TR ran on specific time points (extracted still images)
        1. TR results are stored as `TextDocument` (and ignore all other "sub" types such as `Paragraph`, `Sentence`, `Token`)
        1. the time point of a `TextDocument` is given by its `origins` property (newer apps, e.g., VLM captioners) or by its `Alignment` to a `TimePoint` (older OCR apps)

        # TODO (krim @ 5/1/25): image OCR scenario for the future?

        :return: (a dict from int (millisecond) to TR result text, gold as-is)
        """
        data = Mmif(Path(pred_file).read_text())
        # NOTE that we're also dealing with video scenario
        fps = next((doc.get_property('fps') for doc in data.documents if doc.get_property('fps')), None)
        preds = {}
        # use the last view that has TextDocuments grounded to time points
        for td_view in reversed(data.get_all_views_contain(DocumentTypes.TextDocument)):
            for td in td_view.get_annotations(DocumentTypes.TextDocument):
                tps = self._get_source_timepoints(data, td)
                if not tps:
                    continue
                if len(tps) > 1:
                    warnings.warn(f'{td.long_id} in {pred_file} has {len(tps)} source time points; using the first one only', RuntimeWarning)
                tp = tps[0]
                in_unit = tp.get_property('timeUnit', 'milliseconds')
                ms = tuh.convert(data.get_start(tp), in_unit, 'milliseconds', fps)
                preds[ms] = self._parse_pred_text(td.text_value)
            if preds:
                break
        if not preds:
            raise Exception("No TR view found in the MMIF file. A TR view should contain TextDocument with `origins` (or legacy `origin`) or Alignment to TimePoint annotations.")
        return preds, gold

    def _is_no_text(self, text: str) -> bool:
        return text.strip().rstrip('.').strip().upper() in self.NO_TEXT_MARKERS

    def _parse_pred_text(self, text: str) -> Any:
        """
        Turns the text of a predicted `TextDocument` into the value to
        compare with the gold. In `verbatim` mode, "no text" markers become
        an empty string. In `keyed` mode, the text must be a JSON
        dictionary; anything else (including JSON wrapped in a markdown code
        fence) becomes an empty dictionary, i.e., all keys missed.
        """
        if self._mode == 'verbatim':
            return '' if self._is_no_text(text) else text
        # TODO: JSON in a TextDocument is a stopgap until KIE results have
        # their own annotation types; see
        # https://github.com/clamsproject/clams-vocabulary/issues/13
        try:
            parsed = json.loads(text)
        except ValueError:
            if not self._is_no_text(text):
                warnings.warn(f'not a JSON string: {text!r}', RuntimeWarning)
            return {}
        if not isinstance(parsed, dict):
            warnings.warn(f'not a JSON dictionary: {text!r}', RuntimeWarning)
            return {}
        return parsed

    def _as_items(self, value, drop_no_text: bool = False) -> list:
        """
        Turns a keyed value (a string, a list of strings, or `None`) into a
        list of non-empty strings, for piCER. With ``drop_no_text``, "no
        text" markers are dropped as well (for predicted values).
        """
        if value is None:
            return []
        values = value if isinstance(value, (list, tuple)) else [value]
        items = []
        for v in values:
            if v is None:
                continue
            s = v if isinstance(v, str) else json.dumps(v)
            if not s.strip() or (drop_no_text and self._is_no_text(s)):
                continue
            items.append(s)
        return items

    @classmethod
    def _get_source_timepoints(cls, data: Mmif, ann, _seen=None) -> list:
        """
        Returns the `TimePoint` annotations an annotation (typically a
        `TextDocument`) was derived from, following provenance step by step:

        1. `origins` (a list of IDs), or the legacy `origin` (a single ID),
           is followed recursively until it reaches `TimePoint`s; e.g., a
           KIE TD -> its source OCR TD -> the OCR TD's `TimePoint`.
        1. without either property, the annotation's `Alignment`s to
           `TimePoint`s are used (legacy OCR apps). Sub-structures such as
           paragraphs, sentences and tokens can be aligned to individual
           bounding boxes, but a TD itself is grounded to the
           representative frame.
        """
        seen = set() if _seen is None else _seen
        if ann.long_id in seen:
            return []
        seen.add(ann.long_id)
        if ann.at_type == AnnotationTypes.TimePoint:
            return [ann]
        origins = ann.get_property('origins', None) \
            or ann.get_property('origin', None)
        if not origins:
            return [a for a in ann.get_all_aligned()
                    if a.at_type == AnnotationTypes.TimePoint]
        if isinstance(origins, str):
            origins = [origins]
        tps = []
        for origin in origins:
            tps.extend(cls._get_source_timepoints(data, data[origin], seen))
        return tps

    def _add_sbs_row(self, guid, n_gold, pred_tp, gold_ms, gold_datum,
                     pred_datum, cs_score, ci_score):
        row = [f'{guid} ({n_gold} rows)', pred_tp, gold_datum, pred_datum,
               cs_score, ci_score]
        if self._source_images_loc:
            # find the source image
            image_names = self._source_image_timestamps[guid]
            img_tss = sorted(image_names)
            img_ts_ranges = [(ts, ts + 1) for ts in img_tss]
            img_ts_idx = find_range_index(
                img_ts_ranges, gold_ms, threshold=self.TIMING_MS_THRESHOLD)
            if img_ts_idx == -1:
                # if we could not find the image, just add an empty string
                row.append('')
            else:
                source_image = (Path(self._source_images_loc)
                                / image_names[img_tss[img_ts_idx]])
                # encode with base64 string for html embedding
                b64str = base64.b64encode(
                    source_image.read_bytes()).decode('utf-8')
                row.append(f'<img src="data:image/jpeg;base64,{b64str}" '
                           f'alt="{gold_ms} milliseconds in {guid} video"/>')
        self._sbs.loc[len(self._sbs)] = row

    def _compare_pair(self, guid: str, gold: Any, pred: Any) -> Any:
        """
        In `verbatim` mode, returns the mean CER over gold frames (a frame
        without a prediction scores 100%), cased and uncased. In `keyed`
        mode, returns piCER and key detection counts for each key (see
        `_compare_pair_keyed`).
        """
        if self._mode == 'keyed':
            return self._compare_pair_keyed(guid, gold, pred)
        cased_cers = []
        uncased_cers = []
        matched = set()  # indices of gold ranges matched by a prediction
        # keys of the gold dict is (s, e) range, extract and sort by the start
        gold_ranges = sorted(list(gold.keys()), key=lambda x: x[0])
        for i, (pred_tp, pred_datum) in enumerate(pred.items()):
            range_idx = find_range_index(gold_ranges, pred_tp, threshold=self.TIMING_MS_THRESHOLD)
            if range_idx == -1:
                # this means the prediction is outside of any gold range
                # TODO (krim @ 5/1/25): how to handle this?
                continue
            # otherwise, we have a valid range
            gold_range = gold_ranges[range_idx]
            gold_ms = gold_range[0]  # start of the range
            # print('===', guid, gold_ms)
            gold_datum = gold[gold_range]
            # print(f'comparing\n---\n{pred_str}\n===\n{gold_str}\n---')
            if not gold_datum: # found an instance of null keyed information 8/18/25
                continue
            matched.add(range_idx)
            cs_cer, ci_cer = self._compute_cer(gold_datum, pred_datum)
            # print(f'CER cased: {cs_cers}, uncased: {ci_cers}\n\n')
            if self._do_sbs:
                self._add_sbs_row(guid, len(gold), pred_tp, gold_ms,
                                  gold_datum, pred_datum, cs_cer, ci_cer)
            cased_cers.append(cs_cer)
            uncased_cers.append(ci_cer)
        for range_idx, gold_range in enumerate(gold_ranges):
            gold_datum = gold[gold_range]
            if range_idx in matched or not gold_datum:
                continue
            # a gold frame without a prediction is missed
            cs_cer, ci_cer = self._compute_cer(gold_datum, '')
            if self._do_sbs:
                self._add_sbs_row(guid, len(gold), gold_range[0],
                                  gold_range[0], gold_datum, '', cs_cer,
                                  ci_cer)
            cased_cers.append(cs_cer)
            uncased_cers.append(ci_cer)
        n_gold = sum(1 for datum in gold.values() if datum)
        self._frame_counts[guid] = (n_gold, len(pred), len(matched))
        if len(cased_cers) == 0:
            return -1, -1
        return self._aggregate_cers(cased_cers, uncased_cers)

    def _compare_pair_keyed(self, guid: str, gold: Any, pred: Any) -> dict:
        """
        :return: a dict from key to counts: `tp` (both sides have the key),
            `fn` (gold only), `fp` (prediction only), and `edits_cased`,
            `edits_uncased`, `gold_chars` for piCER over `tp` and `fn`
            frames
        """
        counts = collections.defaultdict(collections.Counter)
        matched = set()  # indices of gold ranges matched by a prediction
        gold_ranges = sorted(list(gold.keys()), key=lambda x: x[0])
        for pred_tp, pred_datum in pred.items():
            range_idx = find_range_index(
                gold_ranges, pred_tp, threshold=self.TIMING_MS_THRESHOLD)
            if range_idx == -1:
                continue
            gold_ms = gold_ranges[range_idx][0]
            gold_datum = gold[gold_ranges[range_idx]]
            if not gold_datum:  # null keyed information
                continue
            matched.add(range_idx)
            frame_cs, frame_ci = self._compare_keyed_frame(
                counts, gold_datum, pred_datum)
            if self._do_sbs:
                self._add_sbs_row(guid, len(gold), pred_tp, gold_ms,
                                  gold_datum, pred_datum, frame_cs, frame_ci)
        for range_idx, gold_range in enumerate(gold_ranges):
            gold_datum = gold[gold_range]
            if range_idx in matched or not gold_datum:
                continue
            # a gold frame without a prediction has all its keys missed
            frame_cs, frame_ci = self._compare_keyed_frame(
                counts, gold_datum, {})
            if self._do_sbs:
                self._add_sbs_row(guid, len(gold), gold_range[0],
                                  gold_range[0], gold_datum, {}, frame_cs,
                                  frame_ci)
        n_gold = sum(1 for datum in gold.values() if datum)
        self._frame_counts[guid] = (n_gold, len(pred), len(matched))
        return dict(counts)

    def _compare_keyed_frame(self, counts, gold_datum: dict,
                             pred_datum: dict) -> Tuple[dict, dict]:
        """
        Adds the counts of one frame to ``counts`` (see
        `_compare_pair_keyed`), and returns the frame's piCER per key,
        cased and uncased.
        """
        frame_cs, frame_ci = {}, {}
        for key in sorted(set(gold_datum) | set(pred_datum)):
            gold_items = self._as_items(gold_datum.get(key))
            pred_items = self._as_items(pred_datum.get(key),
                                        drop_no_text=True)
            if not gold_items and not pred_items:
                continue
            c = counts[key]
            if gold_items and pred_items:
                c['tp'] += 1
            elif gold_items:
                c['fn'] += 1
            else:
                # no gold length to normalize by; counted in precision
                c['fp'] += 1
                continue
            edits_cs, n = picer_counts(gold_items, pred_items, True)
            edits_ci, _ = picer_counts(gold_items, pred_items, False)
            c['edits_cased'] += edits_cs
            c['edits_uncased'] += edits_ci
            c['gold_chars'] += n
            frame_cs[key], frame_ci[key] = edits_cs / n, edits_ci / n
        return frame_cs, frame_ci

    @staticmethod
    def _keyed_scores(c: collections.Counter) -> list:
        """
        :return: piCER cased, piCER uncased, key precision, key recall
        """
        def ratio(num, den):
            return num / den if den else None
        return [ratio(c['edits_cased'], c['gold_chars']),
                ratio(c['edits_uncased'], c['gold_chars']),
                ratio(c['tp'], c['tp'] + c['fp']),
                ratio(c['tp'], c['tp'] + c['fn'])]

    @staticmethod
    def _aggregate_cers(cased_cers, uncased_cers):
        """
        Aggregate CERs by taking the mean, returns two scores (case sensitive and case insensitive) as floats.
        """
        return numpy.mean(cased_cers), numpy.mean(uncased_cers)

    @staticmethod
    def _compute_cer(gold_datum, pred_datum):
        if not pred_datum or not gold_datum:
            cs_cer = 1.0  # if either is empty, we assume 100% error
            ci_cer = 1.0
        else:
            cs_cer = cer(pred_datum, gold_datum, exact_case=True)
            ci_cer = cer(pred_datum, gold_datum, exact_case=False)
        return cs_cer, ci_cer

    def _compare_all(self, golds, preds) -> Any:
        """
        Compare all golds and preds is NOT implemented, hence do not 
        call ``calculate_metrics`` with ``by_guid=False``.
        """
        raise NotImplementedError("Comparing all golds and preds is not implemented. ")

    def write_confusion_matrix(self):
        """
        Not applicable to CER-based evaluation; returns an empty string.
        """
        return ''

    def read_errors(self):
        """
        Returns GUIDs whose prediction file was found but could not be read.
        """
        return [guid for guid, res in self._calculations.items()
                if res is False]

    def _finalize_results(self):
        if self._mode == 'keyed':
            return self._finalize_keyed_results()
        cer_cols = ['GUID', 'mean-CER-cased', 'mean-CER-uncased']
        count_cols = ['gold-frames', 'pred-frames', 'matched-frames']
        rows = []
        for guid, results in self._calculations.items():
            if results is False:
                # the pred file is there but could not be read
                gold = self._read_gold(self.pairs[guid][0])
                n_gold = sum(1 for datum in gold.values() if datum)
                rows.append([guid, None, None, n_gold, 0, 0, 'read-error'])
                continue
            counts = list(self._frame_counts[guid])
            status = 'ok' if counts[2] else 'no-match'
            # (-1, -1): no gold frame with data to score
            scores = [None, None] if results == (-1, -1) else list(results)
            rows.append([guid] + scores + counts + [status])
        df = pd.DataFrame(rows, columns=cer_cols + count_cols + ['status'])
        # average CERs over the GUIDs that could be read, sum the counts
        scored = df[df['status'] != 'read-error']
        average = self._average_results_over_guids(scored[cer_cols])
        average += [df[col].sum() for col in count_cols]
        n_ok = (df['status'] == 'ok').sum()
        average += [f'{n_ok} of {len(df)} ok']
        df.loc[len(df)] = average
        self._results = df.to_csv(index=False, sep=',', header=True)

    def _finalize_keyed_results(self):
        score_cols = ['piCER-cased', 'piCER-uncased', 'key-precision',
                      'key-recall']
        count_cols = ['gold-frames', 'pred-frames', 'matched-frames']
        rows = []
        totals = collections.defaultdict(collections.Counter)
        frame_totals = [0, 0, 0]
        n_ok = 0
        for guid, results in self._calculations.items():
            if results is False:
                # the pred file is there but could not be read
                gold = self._read_gold(self.pairs[guid][0])
                counts = [sum(1 for datum in gold.values() if datum), 0, 0]
                status = 'read-error'
            else:
                counts = list(self._frame_counts[guid])
                status = 'ok' if counts[2] else 'no-match'
            frame_totals = [t + n for t, n in zip(frame_totals, counts)]
            if status == 'read-error':
                rows.append([guid, '*'] + [None] * len(score_cols)
                            + counts + [status])
                continue
            n_ok += status == 'ok'
            pooled = collections.Counter()
            for key, c in sorted(results.items()):
                rows.append([guid, key] + self._keyed_scores(c)
                            + counts + [status])
                totals[key].update(c)
                pooled.update(c)
            rows.append([guid, '*'] + self._keyed_scores(pooled)
                        + counts + [status])
        pooled = collections.Counter()
        total_status = f'{n_ok} of {len(self._calculations)} ok'
        for key, c in sorted(totals.items()):
            rows.append(['TOTAL', key] + self._keyed_scores(c)
                        + frame_totals + [total_status])
            pooled.update(c)
        rows.append(['TOTAL', '*'] + self._keyed_scores(pooled)
                    + frame_totals + [total_status])
        df = pd.DataFrame(rows, columns=['GUID', 'key'] + score_cols
                          + count_cols + ['status'])
        self._results = df.to_csv(index=False, sep=',', header=True)

    @staticmethod
    def _average_results_over_guids(results: pd.DataFrame):
        return ['Average'] + [pd.to_numeric(results[col]).mean()
                              for col in results.columns[1:]]
        
    def write_side_by_side_view(self):
        if self._do_sbs:
            
            def replace_newlines_with_br(text):
                if isinstance(text, str):
                    return text.replace('\n', '<br>')
                elif isinstance(text, dict):
                    s = '<ul>'
                    for k, v in text.items():
                        s += f'  <li>{k}: {v}</li>'
                    s += '</ul>'
                    return s
                return text
            
            def score_dict_to_str(scores) -> str:
                if isinstance(scores, dict):
                    s = '<ul>'
                    for k, v in scores.items():
                        s += f'  <li>{k}: {v:.6f}</li>'
                    s += '</ul>'
                    return s
                return scores
            
            for col in ['gold', 'pred']:
                self._sbs[col] = self._sbs[col].apply(replace_newlines_with_br)
            for col in ['cased_cer', 'uncased_cer']:
                self._sbs[col] = self._sbs[col].apply(score_dict_to_str)
            return self._sbs.to_html(index=False, escape=False,
                                     table_id='sbs-table', 
                                     classes='table table-striped')


if __name__ == "__main__":
    parser = TextRecognitionEvaluator.prep_argparser()
    parser.add_argument('-s', '--sbs', action='store_true',
                        help='include side-by-side comparison of text pieces in the report for visualization', )
    parser.add_argument(
        '--mode', choices=sorted(TextRecognitionEvaluator.GOLD_COLUMNS),
        default='verbatim',
        help='`verbatim` compares transcriptions by CER; `keyed` compares '
             'keyed information (KIE) by piCER (default: %(default)s)')
    args = parser.parse_args()

    evaluator = TextRecognitionEvaluator(
        batchname=args.batchname, gold_loc=args.golds, pred_loc=args.preds,
        sbs=args.sbs, source_images_loc=args.source_directory,
        mode=args.mode)
    evaluator.calculate_metrics(by_guid=True)
    report = evaluator.write_report()
    args.export.write(report.getvalue())
    errors = evaluator.read_errors()
    if errors:
        sys.exit(f'{len(errors)} prediction file(s) could not be read: '
                 + ', '.join(errors))
