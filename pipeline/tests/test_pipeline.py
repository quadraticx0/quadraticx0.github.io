import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from common import genus_X0, field_info, j_display  # noqa: E402
from seed_import import parse_j  # noqa: E402


class TestCommon(unittest.TestCase):
    def test_genus(self):
        # genera of X_0(N) from the literature (e.g. the tables of [AKMNOV24] and [NN26])
        known = {11: 1, 22: 2, 37: 2, 58: 6, 66: 9, 70: 9, 78: 11, 93: 9, 96: 9, 100: 7, 103: 8, 108: 10,
                 121: 6, 125: 8, 127: 10, 64: 3, 81: 4, 49: 1, 36: 1, 1: 0}
        for N, g in known.items():
            self.assertEqual(genus_X0(N), g, N)

    def test_field(self):
        self.assertEqual(field_info(-1)['lmfdb'], '2.0.4.1')
        self.assertEqual(field_info(-7)['lmfdb'], '2.0.7.1')
        self.assertEqual(field_info(29)['lmfdb'], '2.2.29.1')
        self.assertEqual(field_info(2885)['lmfdb'], '2.2.2885.1')

    def test_parse_j(self):
        self.assertEqual(parse_j('1728', -1), (1728, 0))
        self.assertEqual(parse_j('-56147767009798464000 \\sqrt{29} + 302364978924945672000', 29),
                         (302364978924945672000, -56147767009798464000))
        self.assertEqual(parse_j('3274057859072\\sqrt{33} - 18808030478336', 33), (-18808030478336, 3274057859072))
        self.assertEqual(j_display(-18808030478336, 3274057859072, 33), '3274057859072√33 − 18808030478336')


if __name__ == '__main__':
    unittest.main()
