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


class TestIsiRs(unittest.TestCase):
    def test_isi_rs_kosong_sahaja(self):
        import json
        import tempfile
        import posisi_f3 as P
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, 'rs_pasaran.csv'), 'w') as f:
                f.write('tarikh,ticker,rs,skor,mutlak12,mansfield,rs_industri\n'
                        '2026-12-04,FRHC,92,0.5,40.0,12.0,70\n2026-12-04,AAA,50,0.1,1.0,1.0,40\n')
            json.dump({'spy_atas200': {'2026-12-04': True}}, open(os.path.join(d, 'status.json'), 'w'))
            lama = {('FRHC', '2026-12-04'): {'rs_rating': '', 'gred_industri': 'E'},
                    ('AAA', '2026-12-04'): {'rs_rating': 61, 'gred_industri': 'B'},
                    ('ZZZ', '2026-12-04'): {'rs_rating': ''}}
            self.assertEqual(P.isi_rs_kosong(lama, d), 1)
            self.assertEqual(lama[('FRHC', '2026-12-04')]['rs_rating'], 92)
            self.assertEqual(lama[('FRHC', '2026-12-04')]['gred_rs'], 'A')
            self.assertEqual(lama[('FRHC', '2026-12-04')]['gred_industri'], 'E')
            self.assertEqual(lama[('AAA', '2026-12-04')]['rs_rating'], 61)
            self.assertEqual(lama[('ZZZ', '2026-12-04')]['rs_rating'], '')


if __name__ == '__main__':
    unittest.main()
