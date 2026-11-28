import unittest

from common.metrics import cer, map_keys, picer_counts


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


class TestMapKeys(unittest.TestCase):

    def test_swapped_keys_are_mapped_back(self):
        frames = [({'first': ['Smith'], 'last': ['John']},
                   {'first': ['John'], 'last': ['Smith']})]
        self.assertEqual(map_keys(frames), {'first': 'last', 'last': 'first'})

    def test_correct_keys_keep_their_names(self):
        frames = [({'director': ['Sheehan'], 'producer': ['Hatch']},
                   {'director': ['Sheehan'], 'producer': ['Hatch']})]
        self.assertEqual(map_keys(frames),
                         {'director': 'director', 'producer': 'producer'})

    def test_mapping_is_one_to_one_over_the_corpus(self):
        # `producer` is used for directors twice and for a producer once:
        # it maps to `director`, and the producer frame stays wrong
        frames = [({'director': ['Sheehan']}, {'producer': ['Sheehan']}),
                  ({'director': ['Kim']}, {'producer': ['Kim']}),
                  ({'producer': ['Hatch']}, {'producer': ['Hatch']})]
        self.assertEqual(map_keys(frames), {'producer': 'director'})

    def test_values_of_different_frames_are_not_compared(self):
        # same strings, but never in the same frame: no reason to map
        frames = [({'director': ['Sheehan']}, {}),
                  ({}, {'cast': ['Sheehan']})]
        self.assertEqual(map_keys(frames), {})

    def test_no_keys(self):
        self.assertEqual(map_keys([({}, {})]), {})


if __name__ == '__main__':
    unittest.main()
