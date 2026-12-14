# Status trend (D10+H2) dan Stage bagi saham papertrade F Top 100 yang TIADA dalam stor harga repo (14 Dis 2026).
#
# Papertrade F diimbas atas semua saham AS (tiada tapisan Shariah), tetapi harian/trend dan harian/stage dikira oleh
# jana_db.py daripada stor repo (senarai Shariah) sahaja, jadi ~400 daripada ~650 saham F memapar Trend / 52W / Stage /
# Sejak beli kosong. Harga saham itu hanya ada dalam folder sementara jejak_f.yml (cs_hadapan25.py harga, tidak dikomit);
# skrip ini dijalankan di sana dan menulis dokumen kecil ke jejak_f3/ (dikomit bersama posisi.csv). jana_db.py
# menambah baris saham yang belum ada ke harian/trend dan harian/stage. Kiraan = trend_status.dokumen / stage.dokumen
# yang sama; kuintil ATR% dan lonjakan 5 sesi dikira atas alam harga folder itu (semua saham AS), bukan stor Shariah.
#
# Guna: python3 BacktestShariah2/standard/papar_f3.py --stor DIR
import argparse, csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BS2 = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import trend_status as TS  # noqa: E402
import stage as ST  # noqa: E402

POSISI = os.path.join(BS2, 'jejak_f3', 'posisi.csv')
TREND = os.path.join(BS2, 'jejak_f3', 'trend.json')
STAGE = os.path.join(BS2, 'jejak_f3', 'stage.json')


def saham_f3(path=POSISI):
    if not os.path.exists(path):
        return set()
    with open(path, encoding='utf-8') as f:
        return {r['saham'] for r in csv.DictReader(f) if r.get('saham')}


def gabung(doc, tambahan):
    """Tambah baris `tambahan` (dokumen sama jenis) bagi saham yang belum ada dalam `doc`; lajur mesti sama."""
    if not tambahan or tambahan.get('lajur') != doc.get('lajur'):
        return doc, 0
    ada = {r[0] for r in doc['rows']}
    baru = [r for r in tambahan.get('rows', []) if r[0] not in ada]
    doc['rows'] = doc['rows'] + baru
    if isinstance(doc.get('nota'), dict) and isinstance(tambahan.get('nota'), dict):
        doc['nota'] = {**{k: v for k, v in tambahan['nota'].items() if k not in ada}, **doc['nota']}
    return doc, len(baru)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--stor', required=True); ap.add_argument('--posisi', default=POSISI)
    a = ap.parse_args(argv)
    saham = saham_f3(a.posisi)
    if not saham:
        print('papar_f3: tiada posisi F'); return
    H, nota = TS.muat_harga(a.stor, None, lajur=('date', 'open', 'high', 'low', 'close', 'volume'))
    I, _ = TS.muat_harga(a.stor, None, fail=('harga_idx.csv',))
    lama = json.load(open(TREND, encoding='utf-8')) if os.path.exists(TREND) else None
    t = TS.bawa_semalam(TS.dokumen(H, saham, nota, I), lama)
    s = ST.dokumen(H, saham, I)
    for p, d in ((TREND, t), (STAGE, s)):
        open(p, 'w', encoding='utf-8').write(json.dumps(d, separators=(',', ':'), ensure_ascii=False))
    ada = sum(1 for r in t['rows'] if r[1] is not None)
    print(f"papar_f3: {len(saham)} saham F, {ada} ada status trend, tarikh {t['tarikh']}")


if __name__ == '__main__':
    main()
