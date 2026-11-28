import contextlib
import io
import unittest

from TextRecognition.evaluate import TextRecognitionEvaluator

IO_ARGS = ['-p', 'preds', '-g', 'golds']


class TestGuidsOption(unittest.TestCase):

    def parse(self, *args):
        parser = TextRecognitionEvaluator.prep_argparser()
        return parser.parse_args(IO_ARGS + list(args))

    def test_guids_parsed(self):
        args = self.parse('--guids', 'cpb-aacip-1', 'cpb-aacip-2')
        self.assertEqual(args.guids, ['cpb-aacip-1', 'cpb-aacip-2'])
        self.assertIsNone(args.batchname)

    def test_batch_options_leave_guids_empty(self):
        self.assertIsNone(self.parse('-b', 'some-batch').guids)
        self.assertIsNone(self.parse('--batchnames', 'a', 'b').guids)

    def test_mutually_exclusive(self):
        for args in (['-b', 'a', '--guids', 'g'],
                     ['--batchnames', 'a', 'b', '--guids', 'g'],
                     ['-b', 'a', '--batchnames', 'b']):
            with self.subTest(args=args), \
                    contextlib.redirect_stderr(io.StringIO()), \
                    self.assertRaises(SystemExit):
                self.parse(*args)

    def test_constructor_rejects_both(self):
        with self.assertRaises(ValueError):
            TextRecognitionEvaluator(batchname='some-batch', guids=['g'],
                                     gold_loc='golds', pred_loc='preds')


if __name__ == '__main__':
    unittest.main()
