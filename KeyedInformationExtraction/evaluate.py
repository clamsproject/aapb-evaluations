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

from TextRecognition.evaluate import TextRecognitionEvaluator
from common.metrics import cer


class KeyedInformationExtractionEvaluator(TextRecognitionEvaluator):
    """
    Evaluating Keyed Information Extraction (KIE) results, a task that extends
    general text recognition (OCR) by constructing structured mappings from
    predefined category sets to portions of recognized text. Specifically,
    KIE extends basic OCR by adding semantic categorization - instead of just
    extracting raw text, the system must organize recognized content into
    meaningful, predefined categories. This structured approach enables
    downstream applications to directly access specific information types.

    Example: Chyron Text Processing
    From chyron images, KIE can extract a three-key dictionary:
    - `name-as-written`: Person's name exactly as displayed in source
    - `name-normalized`: Standardized name format
    - `attributes`: Role/title/location information

    For valid KIE evaluation, both gold standard annotations and system
    predictions must use identical category schemas. Mismatched categories
    will result in invalid comparisons and unreliable metrics. Performance
    is measured using Character Error Rate calculated separately
    for each information category, as reported for both case-sensitive
    and case-insensitive variants, and overall averaged across all categories.
    """

    def _read_gold(self, gold_file: Union[str, Path], **kwargs) -> Dict[Tuple[int, int], Dict[str, Any]]:
        """
        To handle both timepoint-wise gold annotations (transcribed-X series) and 
        timeframe-wise gold annotations (newshour-chyron) 
        this will read csv data and 
        
        :return: a dict from (start, end) tuple to text, where start (inclusive) and end (exclusive) are in milliseconds. For timepoint-wise annotation (with `at` column in the gold data), start will be the `at` value, end will be `at`+1. 
        
        """
        df = super()._get_gold_data(gold_file)

        return {(row['start'], row['end']): row['keyed-information'] for _, row in df.iterrows()}

    def _parse_pred_text(self, text: str) -> Any:
        """
        KIE TDs (the last TD view, with provenance to the OCR TDs or the
        frames, see `TextRecognitionEvaluator._read_pred`) hold JSON
        dictionaries. An unparsable text becomes a dictionary of empty
        values.
        """
        try:
            return json.loads(text)
        except ValueError:
            warnings.warn(f"not a valid JSON string: {text!r}", RuntimeWarning)
            return {"name-as-written": "", "name-normalized": "", "attributes": []}

    @staticmethod
    def _missing_pred(gold_datum):
        """
        The prediction value of a gold frame without a prediction: an empty
        value for each gold key.
        """
        return {key: '' for key in gold_datum}

    @staticmethod
    def _aggregate_cers(cased_cers, uncased_cers):
        """
        Aggregates the results from cased and uncased dictionaries.
        Returns two dicts (case sensitive and case insensitive) with 
        three float scores (for each key)
        """
        cased_score_collection = collections.defaultdict(list)
        uncased_score_collection = collections.defaultdict(list)
        for cer in cased_cers:
            for key, score in cer.items():
                cased_score_collection[key].append(score)
        for cer in uncased_cers:
            for key, score in cer.items():
                uncased_score_collection[key].append(score)
        
        cased_means = {key: float(numpy.mean(scores)) if scores else 0.0 for key, scores in cased_score_collection.items()}
        uncased_means = {key: float(numpy.mean(scores)) if scores else 0.0 for key, scores in uncased_score_collection.items()}
        
        return cased_means, uncased_means

    @staticmethod
    def _compute_cer(gold_datum, pred_datum):
        """
        Computes CER score for each key in the gold and pred dictionaries.
        Returns CER scores under the same keys.
        """
        # validate that both gold and pred are dictionaries with the same keys
        if not isinstance(gold_datum, dict) or not isinstance(pred_datum, dict):
            raise ValueError("Both gold and pred must be dictionaries with the same keys.")
        if set(gold_datum.keys()) != set(pred_datum.keys()):
            raise ValueError("Gold and pred dictionaries must have the same keys.")
        cased_cers = {}
        uncased_cers = {}
        for key in gold_datum:
            gold_value = gold_datum[key]
            pred_value = pred_datum[key]
            gold_value = ''.join(gold_value) if isinstance(gold_value, list) else gold_value
            pred_value = ''.join(pred_value) if isinstance(pred_value, list) else pred_value
            if isinstance(gold_value, str) and isinstance(pred_value, str):
                if (len(gold_value) == 0 and len(pred_value) > 0) or (len(pred_value) == 0 and len(gold_value) > 0):
                    cased_cers[key] = 1.0
                    uncased_cers[key] = 1.0
                elif len(gold_value) == 0 and len(pred_value) == 0:
                    cased_cers[key] = 0.0
                    uncased_cers[key] = 0.0
                else:
                    cased_cers[key] = cer(pred_value, gold_value, exact_case=True)
                    uncased_cers[key] = cer(pred_value, gold_value, exact_case=False)
        return cased_cers, uncased_cers

    def _compare_all(self, golds, preds) -> Any:
        """
        Compare all golds and preds is NOT implemented, hence do not 
        call ``calculate_metrics`` with ``by_guid=False``.
        """
        raise NotImplementedError("Comparing all golds and preds is not implemented.")

    @staticmethod
    def _average_results_over_guids(results: pd.DataFrame):
        average_lists = []

        for col in results.columns[1:]:
            col_df = pd.DataFrame(results[col].tolist())
            col_avg = [col_df[c].mean() for c in col_df.columns]
            average_lists.append(col_avg)
        return ['Average'] + average_lists


if __name__ == "__main__":
    parser = KeyedInformationExtractionEvaluator.prep_argparser()
    parser.add_argument('-s', '--sbs', action='store_true',
                        help='include side-by-side comparison of text pieces in the report for visualization', )
    args = parser.parse_args()

    evaluator = KeyedInformationExtractionEvaluator(batchname=args.batchname, gold_loc=args.golds, pred_loc=args.preds, sbs=args.sbs)
    evaluator.calculate_metrics(by_guid=True)
    report = evaluator.write_report()
    args.export.write(report.getvalue())
    errors = evaluator.read_errors()
    if errors:
        sys.exit(f'{len(errors)} prediction file(s) could not be read: '
                 + ', '.join(errors))
