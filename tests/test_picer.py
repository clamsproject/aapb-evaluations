import unittest

from common.metrics import cer, picer_counts


class TestPicerCounts(unittest.TestCase):

    def picer(self, gold, pred, exact_case=True):
        edits, n = picer_counts(gold, pred, exact_case)
        return edits / n

    def test_single_item_equals_cer(self):
        for gold, pred in [('REP. FRED HEMMINGS (R)', 'REP FRED HEMMlNGS'),
                           ('Takamine, Dwight', 'TAKAMINE DWIGHT'),
                           ('abc', 'abcdefgh')]:
            for exact_case in (True, False):
                self.assertAlmostEqual(
                    self.picer([gold], [pred], exact_case),
                    cer(pred, gold, exact_case))

    def test_order_does_not_matter(self):
        gold = ['House Minority Floor Leader', 'R-Hawaii Kai']
        self.assertEqual(self.picer(gold, list(reversed(gold))), 0)

    def test_missing_item_is_deleted(self):
        gold = ['House Minority Floor Leader', 'R-Hawaii Kai']
        edits, n = picer_counts(gold, ['House Minority Floor Leader'], True)
        self.assertEqual((edits, n), (12, 39))

    def test_extra_item_is_inserted(self):
        gold = ['R-Hawaii Kai']
        edits, n = picer_counts(gold, ['R-Hawaii Kai', 'Honolulu'], True)
        self.assertEqual((edits, n), (8, 12))

    def test_pairing_minimizes_total_edits(self):
        gold = ['House Minority Floor Leader', 'R-Hawaii Kai']
        pred = ['R-Hawaii Kia', 'House Minorty Floor Leadr', 'Honolulu']
        # Kai/Kia (2) + two dropped letters (2) + unpaired Honolulu (8)
        self.assertEqual(picer_counts(gold, pred, True), (12, 39))

    def test_one_prediction_pairs_with_one_gold_item(self):
        gold = ['House Minority Floor Leader', 'R-Hawaii Kai']
        pred = ['House Minority Floor Leader', 'House Minority Floor Leader']
        # the second copy pairs with R-Hawaii Kai, not the same gold item
        edits, _ = picer_counts(gold, pred, True)
        self.assertGreater(edits, 0)

    def test_empty_prediction(self):
        self.assertEqual(picer_counts(['abc', 'de'], [], True), (5, 5))


if __name__ == '__main__':
    unittest.main()
