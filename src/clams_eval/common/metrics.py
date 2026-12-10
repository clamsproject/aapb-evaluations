"""
Module to provide some evaluation metrics commonly used in AAPB-CLAMS
collaboration. Usually providing wrappers around existing libraries, such
as scipy, jiwer, etc. to provide a common interface for evaluation.

"""
from sklearn.metrics import precision_recall_fscore_support as skprecision_recall_fscore_support
from sklearn.metrics import classification_report as skclassification_report
from scipy.optimize import linear_sum_assignment
import jiwer
import numpy

# Metric key constants
MACRO_AVG_PRECISION = 'MAC_AVG_P'
MACRO_AVG_RECALL = 'MAC_AVG_R'
MACRO_AVG_F1 = 'MAC_AVG_F' 


def casing_text(text, ignore_case):
    """Includes any text preprocessing we would like to add, currently only casing"""
    if ignore_case:
        if isinstance(text, list):
            text = [t.upper() for t in text]
        else:
            text = text.upper()
    return text


def wer(pred_text, gold_text, exact_case):
    pred = casing_text(pred_text, not exact_case)
    gold = casing_text(gold_text, not exact_case)
    return jiwer.wer(reference=gold, hypothesis=pred)


def cer(pred_text, gold_text, exact_case):
    pred = casing_text(pred_text, not exact_case)
    gold = casing_text(gold_text, not exact_case)
    return jiwer.cer(reference=gold, hypothesis=pred)


def char_edits(gold_text, pred_text, exact_case):
    """
    Returns the number of character edits (substitutions, deletions and
    insertions) from the gold text to the predicted text, and the length
    of the gold text, both as jiwer counts them for CER (so that
    ``edits / length == cer(pred_text, gold_text, exact_case)``).
    """
    out = jiwer.process_characters(
        reference=casing_text(gold_text, not exact_case),
        hypothesis=casing_text(pred_text, not exact_case))
    edits = out.substitutions + out.deletions + out.insertions
    return edits, out.hits + out.substitutions + out.deletions


def picer_counts(gold_items, pred_items, exact_case):
    """
    Permutation invariant character edit counts between two unordered
    lists of non-empty strings (piCER, see
    https://github.com/clamsproject/aapb-evaluations/issues/51).

    Gold and predicted items are paired 1:1 by a Hungarian assignment that
    minimizes the total number of edits. Unpaired gold items count as
    deletions, and unpaired predicted items as insertions. With one item
    on each side, this is the plain CER.

    :return: (edits, gold length); piCER is ``edits / gold length``
    """
    gold_lens = [len(g.strip()) for g in gold_items]
    pred_lens = [len(p.strip()) for p in pred_items]
    if not gold_items or not pred_items:
        return sum(gold_lens) + sum(pred_lens), sum(gold_lens)
    costs = numpy.array([[char_edits(g, p, exact_case)[0]
                          for p in pred_items] for g in gold_items])
    rows, cols = linear_sum_assignment(costs)
    edits = int(costs[rows, cols].sum())
    paired_gold, paired_pred = set(rows.tolist()), set(cols.tolist())
    edits += sum(n for i, n in enumerate(gold_lens) if i not in paired_gold)
    edits += sum(n for j, n in enumerate(pred_lens) if j not in paired_pred)
    return edits, sum(gold_lens)


def map_keys(frames, exact_case=True):
    """
    Finds one corpus-wide, one-to-one mapping from predicted keys to gold
    keys of keyed information that minimizes the total piCER edits, like
    the speaker mapping of diarization error rate.

    The cost of mapping a predicted key to a gold key sums, over the
    frames, the piCER edits between the gold key's values and the
    predicted key's values of the same frame; values of different frames
    are never compared. A key left unmapped costs the length of all its
    values (deleted gold values, or inserted predicted values). On a tie,
    a key keeps its own name, and a key is left unmapped rather than
    mapped to another name for no gain.

    :param frames: ``(gold, pred)`` pairs of dicts from key to a list of
        non-empty strings, one pair per matched frame
    :return: a dict from predicted key to gold key, for the mapped keys
    """
    gold_keys = sorted({k for gold, _ in frames for k, v in gold.items() if v})
    pred_keys = sorted({k for _, pred in frames for k, v in pred.items() if v})
    n_gold, n_pred = len(gold_keys), len(pred_keys)
    if not n_gold or not n_pred:
        return {}
    # rows: gold keys, then a "no gold key" row per predicted key;
    # columns: predicted keys, then a "no predicted key" column per gold key
    unreachable = float('inf')
    costs = numpy.full((n_gold + n_pred, n_pred + n_gold), unreachable)
    costs[n_gold:, n_pred:] = 0
    for i, g in enumerate(gold_keys):
        costs[i, n_pred + i] = sum(len(v.strip()) for gold, _ in frames
                                   for v in gold.get(g, []))
        for j, p in enumerate(pred_keys):
            costs[i, j] = sum(
                picer_counts(gold.get(g, []), pred.get(p, []), exact_case)[0]
                for gold, pred in frames if gold.get(g) or pred.get(p))
            # tie-breaks, below one edit: keep the own name, and do not
            # rename a key for no gain
            costs[i, j] += -0.5 if g == p else 0.25
    for j, p in enumerate(pred_keys):
        costs[n_gold + j, j] = sum(len(v.strip()) for _, pred in frames
                                   for v in pred.get(p, []))
    rows, cols = linear_sum_assignment(costs)
    return {pred_keys[c]: gold_keys[r] for r, c in zip(rows, cols)
            if r < n_gold and c < n_pred}


def precision_recall_fscore(y_true, y_pred, **kwargs):
    """
    Wrapper for sklearn.metrics.precision_recall_fscore_support
    See https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html#sklearn.metrics.precision_recall_fscore_support
    for more information.
    """
    p, r, f, s = skprecision_recall_fscore_support(y_true, y_pred, **kwargs)
    return p, r, f


def classification_report(y_true, y_pred, **kwargs):
    """
    Wrapper for sklearn.metrics.classification_report
    See https://scikit-learn.org/stable/modules/generated/sklearn.metrics.classification_report.html#sklearn.metrics.classification_report
    for more information.
    """
    return skclassification_report(y_true, y_pred, **kwargs)