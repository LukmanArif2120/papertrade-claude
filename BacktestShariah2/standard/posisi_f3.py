# Posisi Papertrade F (Top 100 "Setiap minggu") dalam bentuk baris yang SAMA dengan Papertrade C (papertrade/claude*.csv),
# supaya dashboard memapar F dengan jadual, KPI, peta dan gred yang sama seperti M dan N (permintaan pengguna 11 Dis 2026:
# "table dan lain lain tu sama standard ... tempat M dan N punya tab perlu ada juga papertrade F").
#
# Sumber: jejak_f3/lejar.csv (dijana kajian/carian_setup/cs_hadapan25.py). Fail ini TIDAK mengubah peraturan atau angka
# papertrade F; ia hanya menyusun semula baris lejar:
#   satu baris = satu setup (kaedah = ID setup Fxxxx) membeli satu saham pada satu tarikh (diambil=1, sudah dibeli);
#   lorong 1 (keluar kaedah) = cara B: stop 4×ATR14, pegang >= 20 sesi, jual selepas tutup bawah purata 20 hari;
#   lorong 2 (lajur *_henti)  = cara "pegang lebih lama" (status_50 dalam lejar).
# Untung % = harga ÷ harga beli − 1 TANPA kos, sama dengan Papertrade C; lejar (untung_B/_50) menolak kos 0.5% — angka
# ujian lulus/gagal F kekal daripada lejar/ringkas.json, bukan fail ini.
# Gred (sektor, industri, RS, pemangkin, QR, kewangan) dikira oleh gred.py tambah — alat yang sama dengan Papertrade C —
# sekali bagi setiap (saham, tarikh isyarat) baharu dan disimpan semula daripada jejak_f3/posisi.csv pada larian berikutnya
# (gred direkod pada hari isyarat, tidak dikira semula). Gred bagi isyarat yang dikira selepas hari isyaratnya ditanda
# "dikira lewat" dalam gred_pada (cth. isi pertama 11 Dis 2026 bagi isyarat 4-10 Dis).
#
# Guna: python3 BacktestShariah2/standard/posisi_f3.py [--lejar …] [--keluar …] [--tanpa-gred]
import argparse, csv, os, subprocess, sys, tempfile
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
BS2 = os.path.dirname(HERE)
LEJAR = os.path.join(BS2, 'jejak_f3', 'lejar.csv')
KELUAR = os.path.join(BS2, 'jejak_f3', 'posisi.csv')
BULAN = ['Jan', 'Feb', 'Mac', 'Apr', 'Mei', 'Jun', 'Jul', 'Ogo', 'Sep', 'Okt', 'Nov', 'Dis']
GRED = ['sektor_us', 'industri_us', 'gred_sektor', 'skor_sektor', 'gred_industri', 'skor_industri', 'rs_rating', 'gred_rs',
        'rs_sah', 'rs_tanda', 'rs_industri', 'rs_sumber', 'gred_pemangkin', 'mata_pemangkin', 'pemangkin', 'pemangkin_url',
        'tarikh_earnings', 'hari_ke_earnings', 'sumber_earnings', 'gred_qr', 'gred_keseluruhan', 'gred_pada',
        'gred_kewangan', 'kewangan_ringkas', 'kewangan_tempoh']
LAJUR = ['tarikh_beli', 'saham', 'kaedah', 'id_kaedah', 'sektor', 'industri', 'harga_beli', 'unit', 'harga_terkini', 'untung_pct',
         'hari', 'henti', 'isyarat_keluar', 'keluar', 'tarikh_keluar', 'harga_keluar', 'untung_akhir_pct', 'sumber',
         'tarikh_isyarat', 'keluar_henti', 'tarikh_keluar_henti', 'harga_keluar_henti', 'untung_henti_pct', 'status_henti',
         'tutup_semua', 'kedudukan'] + GRED


def iso(t):
    t = (t or '').strip()
    return f'{t[:4]}-{t[4:6]}-{t[6:8]}' if len(t) == 8 and t.isdigit() else t


def pendek(t):
    t = iso(t)
    return f'{int(t[8:10])} {BULAN[int(t[5:7]) - 1]}' if len(t) == 10 else t


def f(v, dp=4):
    try:
        return round(float(v), dp)
    except (TypeError, ValueError):
        return ''


def untung(harga, beli):
    h, b = f(harga), f(beli)
    return round((h / b - 1) * 100, 2) if h != '' and b not in ('', 0) else ''


def kedudukan():
    """ID setup -> kedudukan Top 100 (kohort.json ahli, jika ada)."""
    import json
    p = os.path.join(BS2, 'jejak_f3', 'kohort.json')
    try:
        ahli = json.load(open(p, encoding='utf-8')).get('ahli') or []
    except (OSError, ValueError):
        return {}
    out = {}
    for i, a in enumerate(ahli, 1):
        k = a.get('id') if isinstance(a, dict) else a
        if k:
            out[k] = (a.get('kedudukan') or a.get('kd') or i) if isinstance(a, dict) else i
    return out


def teks_keluar(sebab, tarikh, harga, lalai):
    """Teks isyarat keluar ikut kosa kata Papertrade C (halaman jenisKeluar: henti / isyarat / masa)."""
    s = (sebab or '').strip()
    awal = f'henti rugi ({s})' if s.startswith('stop loss') else f'isyarat jual kaedah ({s})' if s == 'trend tamat' \
        else (s or lalai)
    return f'Keluar: {awal} ({pendek(tarikh)} @ {f(harga, 2)})'


def baris(r, kd):
    """Satu baris lejar (diambil=1, sudah dibeli) -> baris bentuk Papertrade C."""
    tutup1, tutup2 = r['status_B'] == 'TUTUP', r['status_50'] == 'TUTUP'
    hb, stop = f(r['harga_beli']), f(r['stop'])
    o = dict(tarikh_beli=iso(r['tarikh_beli']), saham=r['saham'], kaedah=r['id'], id_kaedah=r['id'], harga_beli=hb, unit=1,
             henti=stop, sumber='f3', tarikh_isyarat=iso(r['tarikh_isyarat']), hari=r['sesi_B'] or '', kedudukan=kd.get(r['id'], ''))
    if tutup1:
        o.update(keluar=True, tarikh_keluar=iso(r['tarikh_jual_B']), harga_keluar=f(r['harga_jual_B']),
                 harga_terkini=f(r['harga_jual_B']), untung_pct=untung(r['harga_jual_B'], hb), untung_akhir_pct=untung(r['harga_jual_B'], hb),
                 isyarat_keluar=teks_keluar(r['sebab_B'], r['tarikh_jual_B'], r['harga_jual_B'], 'cara B'))
    else:
        o.update(keluar=False, harga_terkini=f(r['harga_terkini']), untung_pct=untung(r['harga_terkini'], hb),
                 isyarat_keluar=f'Pegang (henti {stop:.2f})' if stop != '' else 'Pegang')
    if tutup2:
        o.update(keluar_henti=True, tarikh_keluar_henti=iso(r['tarikh_jual_50']), harga_keluar_henti=f(r['harga_jual_50']),
                 untung_henti_pct=untung(r['harga_jual_50'], hb),
                 status_henti=teks_keluar(r['sebab_50'], r['tarikh_jual_50'], r['harga_jual_50'], 'pegang lebih lama'))
    else:
        o.update(keluar_henti=False, status_henti=f"Pegang lebih lama ({r['sesi_50'] or 0} hari)")
    o['tutup_semua'] = tutup1 and tutup2
    return o


def gred_baharu(kunci, tarikh, sementara):
    """[(saham, tarikh_isyarat ISO)] -> {kunci: {lajur gred}} melalui gred.py tambah (argumen sama dengan harian_c.py)."""
    p = os.path.join(sementara, 'gred_f3.csv')
    with open(p, 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['saham', 'tarikh_isyarat', 'sektor', 'industri'])
        w.writerows([s, t, '', ''] for s, t in kunci)
    cmd = [sys.executable, os.path.join(HERE, 'gred.py'), 'tambah', '--csv', p, '--harga', os.path.join(BS2, 'data', 'harga', 'stor'),
           '--kumpulan', os.path.join(BS2, 'data', 'kumpulan', 'gred_kumpulan.csv'),
           '--peta', os.path.join(BS2, 'papertrade', 'peta_industri.csv'), '--tarikh', tarikh]
    for opt, path in (('--pemangkin', os.path.join(BS2, 'papertrade', 'pemangkin.json')),
                      ('--nasdaq', os.path.join(BS2, 'data', 'pemangkin', 'earnings_nasdaq.json')),
                      ('--kewangan', os.path.join(BS2, 'data', 'kewangan'))):
        if os.path.exists(path):
            cmd += [opt, path]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f'gred.py tambah gagal:\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}')
    out = {}
    for x in csv.DictReader(open(p, newline='', encoding='utf-8')):
        g = {k: x.get(k, '') for k in GRED}
        if x['tarikh_isyarat'] < tarikh:
            g['gred_pada'] = f"{g['gred_pada'] or tarikh} (dikira lewat pada {tarikh}; isyarat {x['tarikh_isyarat']})"
        out[(x['saham'], x['tarikh_isyarat'])] = g
    return out


RS = ['rs_rating', 'gred_rs', 'rs_sah', 'rs_tanda', 'rs_industri', 'rs_sumber']


def isi_rs_kosong(lama, folder_rs=os.path.join(BS2, 'data', 'rs')):
    """Isi lajur RS yang kosong (saham di luar stor Shariah: RS seluruh pasaran baru ditulis untuk saham F sejak
    14 Dis 2026) daripada data/rs/rs_pasaran.csv pada tarikh isyarat. Lajur gred lain tidak disentuh (gred keseluruhan
    tidak memakai RS). Pulang bilangan yang diisi."""
    sys.path.insert(0, HERE)
    import gred as G
    perlu = [k for k, g in lama.items() if not g.get('rs_rating')]
    n, cache = 0, {}
    for saham, t in perlu:
        if t not in cache:
            cache[t] = G.baca_rs_pasaran(folder_rs, t)
        pas, atas = cache[t]
        if pas is None or saham not in pas.index:
            continue
        x = pas.loc[saham].to_dict(); x['rs_sumber'] = 'pasaran'
        G.isi_rs(lama[(saham, t)], x, atas)
        n += 1
    return n


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--lejar', default=LEJAR); ap.add_argument('--keluar', default=KELUAR)
    ap.add_argument('--tanpa-gred', action='store_true', help='jangan kira gred baharu (simpan yang sedia ada sahaja)')
    a = ap.parse_args(argv)
    L = [r for r in csv.DictReader(open(a.lejar, newline='', encoding='utf-8'))
         if r.get('diambil') == '1' and r.get('status_B') in ('TERBUKA', 'TUTUP') and r.get('tarikh_beli')]
    kd = kedudukan()
    R = [baris(r, kd) for r in L]
    lama = {}
    if os.path.exists(a.keluar):
        for x in csv.DictReader(open(a.keluar, newline='', encoding='utf-8')):
            if x.get('gred_pada'):
                lama.setdefault((x['saham'], x['tarikh_isyarat']), {k: x.get(k, '') for k in GRED})
    perlu = sorted({(r['saham'], r['tarikh_isyarat']) for r in R} - set(lama))
    if perlu and not a.tanpa_gred:
        tarikh = max(iso(r['tarikh_isyarat']) for r in L)
        with tempfile.TemporaryDirectory() as tmp:
            lama.update(gred_baharu(perlu, tarikh, tmp))
    n_rs = isi_rs_kosong(lama) if not a.tanpa_gred else 0
    for r in R:
        g = lama.get((r['saham'], r['tarikh_isyarat']), {})
        r.update({k: g.get(k, '') for k in GRED})
        r['sektor'], r['industri'] = r['sektor_us'], r['industri_us']
    R.sort(key=lambda r: (r['tarikh_beli'], r['saham'], r['kaedah']))
    os.makedirs(os.path.dirname(a.keluar), exist_ok=True)
    with open(a.keluar, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, LAJUR); w.writeheader(); w.writerows(R)
    print(f'posisi_f3: {len(R)} baris ({sum(not r["keluar"] for r in R)} dipegang lorong 1, '
          f'{sum(r["tutup_semua"] for r in R)} tutup semua); RS diisi {n_rs}; gred baharu {len(perlu) if not a.tanpa_gred else 0} -> {a.keluar}')


if __name__ == '__main__':
    main()
