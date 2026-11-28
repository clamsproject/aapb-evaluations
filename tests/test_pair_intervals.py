import unittest

from common.helpers import pair_intervals


def point(t):
    return t, t + 1


class TestPairIntervals(unittest.TestCase):

    def test_point_pred_in_gold_span(self):
        golds = [(1000, 5000), (8000, 9000)]
        preds = [point(4000), point(8500), point(7000)]
        self.assertEqual(pair_intervals(golds, preds), [(0, 0), (1, 1)])

    def test_point_pred_near_gold_point(self):
        golds = [point(1000), point(2000)]
        preds = [point(1008), point(2050)]
        self.assertEqual(pair_intervals(golds, preds, tolerance=10),
                         [(0, 0)])

    def test_gold_point_in_pred_span(self):
        golds = [point(65065), point(90000)]
        preds = [(60000, 70001), (80000, 85001)]
        self.assertEqual(pair_intervals(golds, preds, tolerance=10),
                         [(0, 0)])

    def test_overlapping_spans(self):
        golds = [(1000, 3000)]
        preds = [(2500, 4000)]
        self.assertEqual(pair_intervals(golds, preds), [(0, 0)])

    def test_one_to_one_closest_first(self):
        # two predictions near one gold frame: only the closer one pairs
        golds = [point(1000)]
        preds = [point(995), point(1002)]
        self.assertEqual(pair_intervals(golds, preds, tolerance=10),
                         [(0, 1)])

    def test_one_span_pairs_one_gold(self):
        # one predicted span holds two gold points: it pairs with the one
        # nearer its middle, and the other gold stays unpaired
        golds = [point(1000), point(4000)]
        preds = [(0, 6001)]
        self.assertEqual(pair_intervals(golds, preds), [(1, 0)])

    def test_no_candidates(self):
        self.assertEqual(pair_intervals([point(1000)], []), [])
        self.assertEqual(pair_intervals([], [point(1000)]), [])
        self.assertEqual(pair_intervals([point(1000)], [point(2000)],
                                        tolerance=10), [])


if __name__ == '__main__':
    unittest.main()
