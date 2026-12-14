import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'standard'))
import papar_f3 as PF  # noqa: E402


class TestGabung(unittest.TestCase):
    def test_tambah_yang_belum_ada_sahaja(self):
        d = dict(lajur=['saham', 's'], rows=[['AAA', 1]], nota={'AAA': 'x'})
        f = dict(lajur=['saham', 's'], rows=[['AAA', -1], ['FRHC', 1]], nota={'AAA': 'y', 'FRHC': 'z'})
        g, n = PF.gabung(d, f)
        self.assertEqual(n, 1)
        self.assertEqual(g['rows'], [['AAA', 1], ['FRHC', 1]])
        self.assertEqual(g['nota'], {'AAA': 'x', 'FRHC': 'z'})

    def test_lajur_berbeza_diabaikan(self):
        d = dict(lajur=['saham', 's'], rows=[])
        g, n = PF.gabung(d, dict(lajur=['saham', 'p'], rows=[['FRHC', 1]]))
        self.assertEqual(n, 0)
        self.assertEqual(g['rows'], [])


if __name__ == '__main__':
    unittest.main()
