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