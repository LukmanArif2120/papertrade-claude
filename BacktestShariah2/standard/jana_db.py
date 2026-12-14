# jana_db.py — dokumen db dashboard daripada fail repo (tanpa LLM), untuk sesi Claude harian yang hanya MENOLAK fail ke db
# (ArtifactData batch dengan file_path; tugasan_v3 §6). Menggantikan JSON yang dibina dengan tangan oleh rutin 6:02 / 7:47 / 9:35.
#
#   python3 BacktestShariah2/standard/jana_db.py --keluar <folder> [--versi versi.json]
#   -> <folder>/<koleksi>/<doc>.json, <folder>/batch_<n>.json (senarai writes ArtifactData; <= 50 tulisan dan < 900 KB
#      setiap batch) dan <folder>/ringkas.json. --versi: {"papertrade/claude": 14, …} (daripada senarai ArtifactData list)
#      supaya setiap tulisan membawa if_version; dokumen tanpa versi = dokumen baharu.
# Dokumen: papertrade/moomoo, papertrade/claude… (1:1 dengan claude*.csv), papertrade/senarai_beli (dipulihkan 6 Nov 2026),
# papertrade/watchlist(+_2…), prestasi/mae, prestasi/mae_atr (dibahagi), prestasi/harian_kaedah, prestasi/portfolio_slot, analisis/papan, analisis/lift (lift_kaedah.py), analisis/kad_skor (kad_skor.py), analisis/skor_kaedah (skor_kaedah.py), analisis/kaedah_siri (kaedah_siri.py; dibahagi), harian/status,
# harian/trend (trend_status.py), harian/stage (stage.py), posisi/lorong2(+_2…; lorong2_siri.py), institusi/kumpulan (institusi_13f.py), kumpulan/peta (peta_kumpulan.py), robot/kerja (robot_kerja.py; tab Robot). sektor/snapshot dijana oleh tugasan
# mingguan (data/db/sektor_snapshot.json, jika ada; medan posisi dikemas kini di sini).
import argparse, csv, glob, hashlib, json, os, re, statistics as stt, sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
BS2 = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(BS2, 'kod'))
import sahkan as SH  # noqa: E402
from bahagi_db import bahagi, padat, bait, HAD_DB  # noqa: E402
from pecah_claude import nilai, nombor_fail  # noqa: E402

PT = os.path.join(BS2, 'papertrade')
STOR = os.path.join(BS2, 'data', 'harga', 'stor')
MIN_TUTUP = 20
USD_POSISI = 1000
HAD_BATCH = 900_000
STATUS_HARGA = os.path.join(BS2, 'data', 'harga', 'status.json')

PETA_WATCH = {'Saham': 'saham', 'Nama': 'nama', 'Kaedah': 'kaedah', 'Sektor': 'sektor', 'Industri': 'industri',
              'Harga': 'harga_terkini', '% hampir': 'pct_dipenuhi', 'Pencetus': 'pencetus', 'Keadaan semasa': 'sebab',
              'Syarat belum cukup': 'syarat_belum', 'Syarat dipenuhi': 'syarat_dipenuhi', 'Paras pencetus': 'paras',
              'Jarak %': 'jarak_pct', 'Tarikh masuk watchlist': 'ditambah', 'Hari dalam watchlist': 'hari', 'Skor': 'skor',
              'Set': 'set', 'tarikh_data': None, 'dibina': None}


def baris_db(r, peta=None):
    """Baris CSV -> baris db: medan kosong digugurkan, nilai bertaip (sama dengan pecah_claude.nilai)."""
    out = {}
    for k, v in r.items():
        if v in ('', None) or k == 'kewangan_butiran':   # JSON butiran kekal dalam CSV sahaja (had saiz db)
            continue
        if peta is not None:
            if k in peta and peta[k] is None:
                continue
            k = peta.get(k, k)
        out[k] = nilai(v) if k not in ('saham', 'nama', 'kaedah_kongsi', 'tarikh_isyarat', 'tarikh_beli') else v
    return out


def earn_sebenar(db, r, K):
    """Tambah tarikh earnings seterusnya SEBENAR (kalendar gabungan kalendar_earnings.py) kepada baris db (bukan CSV): earn_seb,
    earn_seb_h (hari dagangan dari sesi rujukan), earn_seb_sumber. Sesi rujukan = tarikh QR asal (gred_pada "QR pada X"),
    tarikh_isyarat / tarikh_data, atau hari bekerja sebelum tarikh_beli. Gred QR asal tidak diubah (audit 23 Okt 2026)."""
    from datetime import date, timedelta
    import kalendar_earnings as KE
    m = re.search(r'QR pada (\d{4}-\d\d-\d\d)', r.get('gred_pada') or '')
    t0 = (m.group(1) if m else None) or r.get('tarikh_isyarat') or r.get('tarikh_data')
    if t0:
        D = date.fromisoformat(t0[:10])
    elif r.get('tarikh_beli'):
        D = date.fromisoformat(r['tarikh_beli'][:10]) - timedelta(days=1)
        while D.weekday() > 4:
            D -= timedelta(days=1)
    else:
        return db
    te, sb = KE.seterusnya(K, r.get('saham') or r.get('Saham'), D)
    if te:
        db.update(earn_seb=te.isoformat(), earn_seb_h=int(np.busday_count(D + timedelta(days=1), te + timedelta(days=1))) if te > D else 0,
                  earn_seb_sumber=sb)
    return db


def baca_csv(p):
    return SH.baca(p)[1] if os.path.exists(p) else []


def sah(r):
    return not (SH.benar(r.get('tidak_dibeli')) or SH.benar(r.get('tidak_sah')) or SH.benar(r.get('luar_peraturan')))


# ---------------------------------------------------------------- prestasi (peraturan sama dengan halaman; tugasan_v3 §7)
def prestasi(M, C, mae):
    cl = lambda x: max(0, min(1, x))

    def rows(ak, R):
        out = []
        for r in R:
            if not sah(r) or r.get('harga_beli') in (None, ''):
                continue
            kel = SH.benar(r.get('keluar'))
            u = float(r['untung_akhir_pct'] if kel else r['untung_pct'] or 0)
            k = f"{ak}|{r['saham']}|{r['kaedah']}|{r['tarikh_beli']}"
            out.append(dict(saham=r['saham'], kaedah=r['kaedah'], u=u, keluar=kel, hari=int(float(r.get('hari') or 0)),
                            dd=mae.get(k, min(u, 0))))
        return out

    def kpi(T):
        if not T:
            return {}
        us = [t['u'] for t in T]; w = min(T, key=lambda t: t['u'])
        return dict(dagangan=len(T), kadar_menang=round(100 * sum(u > 0 for u in us) / len(us), 1), untung_purata=round(stt.mean(us), 2),
                    untung_median=round(stt.median(us), 2), rugi_terbesar=round(w['u'], 2), rugi_terbesar_saham=f"{w['saham']} ({w['kaedah']})",
                    hari_purata=round(stt.mean(t['hari'] for t in T), 1), kaedah=len({t['kaedah'] for t in T}), keluar=sum(t['keluar'] for t in T),
                    penurunan_maks_purata=round(stt.mean(t['dd'] for t in T), 2),
                    untung_usd_sama=round(sum(us) / 100 * USD_POSISI, 2), modal_usd_sama=len(T) * USD_POSISI)

    def kaedah(T):
        g = {}
        for t in T:
            g.setdefault(t['kaedah'], []).append(t)
        out = []
        for k, a in g.items():
            us = [t['u'] for t in a]; n = len(a); avg = stt.mean(us); win = sum(u > 0 for u in us) / n
            dd = stt.mean(t['dd'] for t in a); worst = min(us)
            U = 0.6 * cl((avg + 5) / 15) + 0.4 * win; S_ = 0.6 * cl(1 + dd / 10) + 0.4 * cl(1 + worst / 20)
            sk = 100 * U * S_ * min(1, n / 5); gagal = 1 - win
            ntutup = sum(1 for t in a if t['keluar'])
            kep = ('BELUM CUKUP DATA' if ntutup < MIN_TUTUP else
                   'HENTIKAN' if (avg <= -3 or gagal >= .75 or round(sk) < 25) else
                   'TERUSKAN' if round(sk) >= 55 and avg > 0 else 'PERHATI')
            out.append(dict(kaedah=k, n=n, menang=round(100 * win, 1), purata=round(avg, 2), median=round(stt.median(us), 2),
                            terburuk=round(worst, 2), dd=round(dd, 2), gagal=round(100 * gagal, 1),
                            keluar_rugi=sum(1 for t in a if t['keluar'] and t['u'] < 0), tutup=ntutup, skor=round(sk, 1), keputusan=kep))
        return sorted(out, key=lambda x: -x['skor'])

    res = {}
    for nm, T in [('M', rows('M', M)), ('C', rows('C', C)), ('Combine', rows('M', M) + rows('C', C))]:
        K = kaedah(T)
        res[nm] = dict(kpi=kpi(T), kaedah=K, teruskan=[x['kaedah'] for x in K if x['keputusan'] == 'TERUSKAN'],
                       hentikan=[x['kaedah'] for x in K if x['keputusan'] == 'HENTIKAN'],
                       bil={k: sum(x['keputusan'] == k for x in K) for k in ['TERUSKAN', 'PERHATI', 'HENTIKAN', 'BELUM CUKUP DATA']},
                       teruk_gagal=[(x['kaedah'], x['gagal'], x['n']) for x in sorted([x for x in K if x['n'] >= 3], key=lambda x: -x['gagal'])[:5]],
                       teruk_rugi=[(x['kaedah'], x['terburuk']) for x in sorted(K, key=lambda x: x['terburuk'])[:5]],
                       teruk_keluar_rugi=[(x['kaedah'], x['keluar_rugi']) for x in sorted(K, key=lambda x: -x['keluar_rugi'])[:5]],
                       top=[(x['kaedah'], x['skor'], x['purata'], x['menang'], x['n']) for x in K[:5]])
    return res


def penurunan_maks(M, C, stor):
    """prestasi/mae: (rendah terendah sejak hari beli hingga kini, atau hingga sehari sebelum keluar + harga keluar) ÷ harga beli − 1."""
    fr = pd.concat([pd.read_csv(os.path.join(stor, f), usecols=['ticker', 'date', 'low']) for f in ('harga_A.csv', 'harga_B.csv')
                    if os.path.exists(os.path.join(stor, f))])
    L = {t: g.set_index('date')['low'] for t, g in fr.groupby('ticker')}
    out = {}
    for ak, R in (('M', M), ('C', C)):
        for r in R:
            hbv = SH.nombor(r.get('harga_beli'))
            if hbv is None or not hbv or SH.benar(r.get('tidak_dibeli')):
                continue
            k = f"{ak}|{r['saham']}|{r['kaedah']}|{r['tarikh_beli']}"
            b = int(r['tarikh_beli'].replace('-', '')); lo = L.get(r['saham'])
            if lo is None:
                continue
            if SH.benar(r.get('keluar')) and r.get('tarikh_keluar'):
                e = int(r['tarikh_keluar'].replace('-', '')); w = lo[(lo.index >= b) & (lo.index < e)].tolist()
                if SH.nombor(r.get('harga_keluar')) is not None:
                    w.append(float(r['harga_keluar']))
            else:
                w = lo[lo.index >= b].tolist()
            if not w:
                continue
            v = round(min(0.0, (min(w) / hbv - 1) * 100), 2)
            out[k] = min(v, out.get(k, 0.0))
    return out


def atr_isyarat(M, C, stor, n=14):
    """ATR14 % pada bar terakhir sebelum hari beli (hari isyarat) bagi setiap posisi: purata julat benar 14 hari ÷ tutup × 100
    (formula enjin.atr). Dipakai skor kaedah swing v2 untuk MAE ÷ ATR. Kunci sama dengan prestasi/mae."""
    fr = pd.concat([pd.read_csv(os.path.join(stor, f), usecols=['ticker', 'date', 'high', 'low', 'close']) for f in ('harga_A.csv', 'harga_B.csv')
                    if os.path.exists(os.path.join(stor, f))])
    A = {}
    for t, g in fr.groupby('ticker'):
        g = g.drop_duplicates('date', keep='last').sort_values('date').set_index('date'); c = g.close
        tr = pd.concat([g.high - g.low, (g.high - c.shift()).abs(), (g.low - c.shift()).abs()], axis=1).max(axis=1)
        A[t] = (tr.rolling(n).mean() / c * 100).dropna()
    out = {}
    for ak, R in (('M', M), ('C', C)):
        for r in R:
            a = A.get(r.get('saham'))
            if a is None or not r.get('tarikh_beli') or SH.benar(r.get('tidak_dibeli')):
                continue
            s = a[a.index < int(r['tarikh_beli'].replace('-', ''))]
            if len(s):
                out[f"{ak}|{r['saham']}|{r['kaedah']}|{r['tarikh_beli']}"] = round(float(s.iloc[-1]), 3)
    return out


HAD_RINGKAS = 200000


def kod_lajur(R):
    """Baris db -> bentuk padat ikut lajur (dashboard v90): (kolum, jenis, kamus, rows). jenis setiap lajur:
    'b' boolean (0/1), 'k' rentetan berulang (indeks kamus + 1), 'j' senarai/campuran berulang (kamus JSON, indeks + 1),
    '' nilai asal. Medan yang tiada = 0 bagi 'k'/'j', null bagi yang lain. Kamus dikongsi semua bahagian; halaman menyahkod
    kepada objek sama seperti baris_db()."""
    cols = sorted({k for r in R for k in r})
    jenis, kamus, lajur = [], {}, []
    for c in cols:
        v = [r.get(c) for r in R]
        s = [x for x in v if x is not None]
        if s and all(isinstance(x, bool) for x in s):
            jenis.append('b'); lajur.append([None if x is None else int(x) for x in v]); continue
        if s and all(isinstance(x, (str, list)) for x in s):
            js = any(isinstance(x, list) for x in s)
            k = [None if x is None else (json.dumps(x, ensure_ascii=False) if js else x) for x in v]
            u = sorted({x for x in k if x is not None})
            if len(u) < 0.6 * len(R):
                ix = {x: i for i, x in enumerate(u)}; kamus[c] = u
                jenis.append('j' if js else 'k'); lajur.append([0 if x is None else ix[x] + 1 for x in k]); continue
        jenis.append(''); lajur.append(v)
    return cols, jenis, kamus, [list(t) for t in zip(*lajur)]


def ringkas_pt(R, nama, meta, had=HAD_RINGKAS):
    """[(doc_id, dokumen)] padat bagi papertrade/ringkas_c|m (susunan baris dikekalkan):
    <nama> = meta + kolum + jenis + bahagian {id, n, nk} + rows bahagian 1; <nama>_2.._n = {induk, bahagian, rows};
    <nama>_kamus_1.._nk = {induk, kamus: [[lajur, mula, [nilai…]], …]} (senarai panjang dipecah ikut segmen)."""
    cols, jenis, kamus, rows = kod_lajur(R)
    ident = hashlib.sha1(padat(R).encode('utf-8')).hexdigest()[:12]
    asas_kosong = bait(dict(meta, kolum=cols, jenis=jenis, bahagian=dict(id=ident, n=999, nk=999), rows=[]))
    bhg, cur, guna = [], [], asas_kosong
    for r in rows:
        sz = bait(r) + 1
        if cur and guna + sz > had:
            bhg.append(cur); cur, guna = [], 60
        cur.append(r); guna += sz
    bhg.append(cur)
    seg, cur, guna = [], [], 60
    for c, u in kamus.items():
        i = 0
        while i < len(u):
            j, sz = i, 0
            while j < len(u) and (j == i or guna + sz + bait(u[j]) + 1 < had):
                sz += bait(u[j]) + 1; j += 1
            if cur and guna + sz > had:
                seg.append(cur); cur, guna = [], 60
            cur.append([c, i, u[i:j]]); guna += sz + len(c) + 12; i = j
    if cur:
        seg.append(cur)
    out = [(nama, dict(meta, kolum=cols, jenis=jenis, bahagian=dict(id=ident, n=len(bhg), nk=len(seg)), rows=bhg[0]))]
    out += [(f'{nama}_{j}', dict(induk=ident, bahagian=j, rows=b)) for j, b in enumerate(bhg[1:], 2)]
    out += [(f'{nama}_kamus_{j}', dict(induk=ident, kamus=k)) for j, k in enumerate(seg, 1)]
    return out


SESI_GARIS = 60


SPUS_HARIAN = os.path.join(BS2, 'data', 'penanda_aras', 'spus_harian.csv')


def spus_siri(mula=None):
    """{tarikh int YYYYMMDD: (buka, tutup)} daripada data/penanda_aras/spus_harian.csv (disegarkan harian.yml).

    SPUS ialah penanda aras patuh Syariah yang sah bagi repo ini (REVERSE/PENANDA_ARAS_SYARIAH.md);
    SPY bukan. Dashboard memakai siri ini menggantikan SPY dalam setiap perbandingan HADAPAN apabila
    ia lengkap hingga sesi yang sama (audit dashboard v154 pepijat #19, 6 Nov 2026)."""
    if not os.path.exists(SPUS_HARIAN):
        return {}
    d = pd.read_csv(SPUS_HARIAN, comment='#')
    d['t'] = d.tarikh.astype(str).str.replace('-', '', regex=False).astype(int)
    if mula is not None:
        d = d[d.t >= int(mula)]
    return {int(t): (float(o), float(c)) for t, o, c in zip(d.t, d.buka, d.tutup)}


def garis_harga(M, C, stor):
    """prestasi/garis + prestasi/mfe (pratonton dashboard v3).
    garis: tarikh (<= 60 sesi terakhir stor), tutup setiap saham yang masih ada posisi terbuka atau keluar dalam sesi
    terakhir (carta kecil, harga sesi sebelum)
    dan spy [[tarikh, buka, tutup]] sejak belian terawal (banding pasaran). mfe: [[kunci, kenaikan maks %], …] =
    (tinggi tertinggi sejak hari beli hingga kini, atau hingga sehari sebelum keluar lorong kaedah + harga keluar) ÷ harga beli − 1, minimum 0."""
    fr = pd.concat([pd.read_csv(os.path.join(stor, f), usecols=['ticker', 'date', 'high', 'close']) for f in ('harga_A.csv', 'harga_B.csv')
                    if os.path.exists(os.path.join(stor, f))])
    G = {t: g.set_index('date') for t, g in fr.groupby('ticker')}
    hari = sorted(int(d) for d in fr.date.unique())[-SESI_GARIS:]
    mfe, terbuka, mula, mula_t = {}, set(), None, None
    for ak, R in (('M', M), ('C', C)):
        for r in R:
            hbv = SH.nombor(r.get('harga_beli'))
            if hbv is None or not hbv or SH.benar(r.get('tidak_dibeli')):
                continue
            b = int(r['tarikh_beli'].replace('-', '')); mula = b if mula is None else min(mula, b)
            ts = r.get('tutup_semua')
            akhir = max(r.get('tarikh_keluar') or '', r.get('tarikh_keluar_henti') or '').replace('-', '')
            # posisi terbuka, atau keluar dalam sesi terakhir (masih terbuka pada sesi sebelum: perbandingan "sejak semalam")
            if not SH.benar(ts if ts not in (None, '') else r.get('keluar')) or (akhir.isdigit() and len(hari) > 1 and int(akhir) > hari[-2]):
                terbuka.add(r['saham']); mula_t = b if mula_t is None else min(mula_t, b)
            g = G.get(r['saham'])
            if g is None:
                continue
            if SH.benar(r.get('keluar')) and r.get('tarikh_keluar'):
                e = int(r['tarikh_keluar'].replace('-', '')); w = g.high[(g.index >= b) & (g.index < e)].tolist()
                if SH.nombor(r.get('harga_keluar')) is not None:
                    w.append(float(r['harga_keluar']))
            else:
                w = g.high[g.index >= b].tolist()
            if w:
                k = f"{ak}|{r['saham']}|{r['kaedah']}|{r['tarikh_beli']}"
                mfe[k] = max(round(max(0.0, (max(w) / hbv - 1) * 100), 2), mfe.get(k, 0.0))
    hari = [d for d in hari if mula_t is None or d >= mula_t] or hari[-1:]
    rows = []
    for t in sorted(terbuka):
        g = G.get(t)
        if g is None:
            continue
        c = g.close.reindex(hari)
        if c.notna().any():
            rows.append(dict(s=t, c=[None if pd.isna(x) else round(float(x), 2) for x in c]))
    spy = []
    pi = os.path.join(stor, 'harga_idx.csv')
    if os.path.exists(pi) and mula:
        I = pd.read_csv(pi)
        I = I[(I.ticker == 'SPY') & (I.date >= mula)].sort_values('date')
        spy = [[int(d), round(float(o), 2), round(float(c), 2)] for d, o, c in zip(I.date, I.open, I.close)]
    spus = [[t, round(o, 4), round(c, 4)] for t, (o, c) in sorted(spus_siri(mula).items())] if mula else []
    return dict(tarikh=hari, spy=spy, spus=spus, rows=rows), [[k, v] for k, v in sorted(mfe.items())]


TERKINI = os.path.join(BS2, 'data', 'harga', 'terkini.csv')


def harian_kaedah(M, C, stor, terkini=None):
    """prestasi/harian_kaedah (grid prestasi harian setiap kaedah, tab Prestasi): untung harian % setiap kaedah setiap sesi =
    Σ perubahan nilai ÷ Σ nilai awal hari bagi posisi USD_POSISI yang dipegang hari itu (hari beli: tutup lawan harga beli; hari
    keluar lorong kaedah: harga keluar lawan tutup semalam; tiada bar = harga semalam). j = untung purata % (untung akhir bagi
    yang keluar, semasa bagi yang dipegang; sama dengan Prestasi). ev = [[indeks hari, beli, keluar untung, keluar rugi]].
    Akaun M, C dan G (gabung); k 'Semua' = semua kaedah akaun itu. spy = untung harian % SPY. Harga: stor + terkini.csv
    (bar harian terbaharu; stor repo boleh ketinggalan satu sesi)."""
    fail = [os.path.join(stor, f) for f in ('harga_A.csv', 'harga_B.csv', 'harga_idx.csv')] + ([terkini] if terkini else [])
    fr = pd.concat([pd.read_csv(f, usecols=['ticker', 'date', 'close']) for f in fail if os.path.exists(f)])
    fr['date'] = fr.date.astype(int)
    fr = fr.drop_duplicates(['ticker', 'date'], keep='last')
    P = {t: dict(zip(g.date, g.close.astype(float))) for t, g in fr.groupby('ticker')}
    pos = []
    for ak, R in (('M', M), ('C', C)):
        for r in R:
            hb = SH.nombor(r.get('harga_beli'))
            if not sah(r) or not hb or not r.get('tarikh_beli'):
                continue
            kel = SH.benar(r.get('keluar'))
            hk = SH.nombor(r.get('harga_keluar')) if kel else None
            e = int(r['tarikh_keluar'].replace('-', '')) if kel and hk is not None and r.get('tarikh_keluar') else None
            u = SH.nombor(r.get('untung_akhir_pct') if kel else r.get('untung_pct'))
            pos.append((ak, r['kaedah'], r['saham'], int(r['tarikh_beli'].replace('-', '')), e, hb, hk, u or 0.0))
    if not pos:
        return dict(tarikh=[], spy=[], rows=[])
    mula = min(p[3] for p in pos)
    bil = fr[fr.ticker != 'SPY'].date.value_counts()
    hari = sorted(d for d, n in bil.items() if d >= mula and n >= 0.5 * bil.max())   # sesi separa (stor belum lengkap) diabaikan
    ix = {d: i for i, d in enumerate(hari)}
    sp = sorted(P.get('SPY', {}).items())
    spy = []
    for d in hari:
        lalu = [c for t, c in sp if t < d]
        spy.append(round(100 * (P['SPY'][d] / lalu[-1] - 1), 2) if lalu and d in P.get('SPY', {}) else None)
    agg = {}
    for ak, k, s, b, e, hb, hk, u in pos:
        harga = P.get(s, {})
        kunci = ((ak, k), ('G', k), (ak, 'Semua'), ('G', 'Semua'))
        for kk in kunci:
            x = agg.setdefault(kk, dict(pnl=[0.0] * len(hari), asas=[0.0] * len(hari), n=[0] * len(hari), u=[], ev={}))
            x['u'].append(u)
            if b in ix:
                x['ev'].setdefault(ix[b], [0, 0, 0])[0] += 1
            if e in ix:
                x['ev'].setdefault(ix[e], [0, 0, 0])[1 if hk > hb else 2] += 1
        lalu = hb
        for d in hari:
            if d < b:
                continue
            if e is not None and d > e:
                break
            kini = hk if e is not None and d == e else harga.get(d, lalu)
            i = ix[d]
            for kk in kunci:
                x = agg[kk]
                x['pnl'][i] += USD_POSISI * (kini - lalu) / hb; x['asas'][i] += USD_POSISI * lalu / hb; x['n'][i] += 1
            lalu = kini
    no = lambda k: (-1 if k == 'Semua' else int(k[1:]) if k[1:].isdigit() else 9999, k)
    rows = []
    for (ak, k), x in sorted(agg.items(), key=lambda kv: ('MCG'.index(kv[0][0]), no(kv[0][1]))):
        rows.append(dict(a=ak, k=k, np=len(x['u']), j=round(stt.mean(x['u']), 2),
                         d=[round(100 * p / a, 2) if a > 0 else None for p, a in zip(x['pnl'], x['asas'])], n=x['n'],
                         ev=[[i] + v for i, v in sorted(x['ev'].items())]))
    # spus: untung harian % SPUS sejajar `hari` (None jika SPUS belum ada sesi itu); halaman memakainya
    # menggantikan spy apabila lengkap.
    su = spus_siri(hari[0]) if hari else {}
    st_ = sorted(su)
    spus = []
    for d in hari:
        lalu = [t for t in st_ if t < d]
        spus.append(round(100 * (su[d][1] / su[lalu[-1]][1] - 1), 2) if lalu and d in su else None)
    return dict(tarikh=hari, spy=spy, spus=spus, rows=rows)


def pengawas(st, masa):
    """Larian Actions yang sepatutnya sudah siap tetapi belum (untuk sesi tolak db: tembak workflow sekali).
    harian.yml: sesi NYSE terakhir yang tutup >= 9 jam lalu (data Yahoo muktamad); beli.yml: hari ini NY selepas 9:45."""
    try:
        import exchange_calendars as xc
    except ImportError:
        return {}
    c = xc.get_calendar('XNYS'); ny = masa.tz_convert('America/New_York'); hari = ny.normalize().tz_localize(None)
    sesi = [s for s in c.sessions_in_range(hari - pd.Timedelta(days=10), hari)
            if pd.Timestamp(f'{s.date()} 16:00', tz='America/New_York') + pd.Timedelta(hours=9) <= ny]
    jangka = str(sesi[-1].date()) if sesi else ''
    out = dict(malam_sesi=st.get('malam', {}).get('sesi', ''), malam_jangka=jangka,
               beli_tarikh=st.get('beli', {}).get('tarikh', ''), tembak=[])
    if jangka and out['malam_sesi'] < jangka:
        out['tembak'].append('harian.yml')
    if c.is_session(hari) and ny.hour * 60 + ny.minute >= 9 * 60 + 45 and out['beli_tarikh'] != str(hari.date()):
        out['beli_jangka'] = str(hari.date()); out['tembak'].append('beli.yml')
    return out


def _jalur_tingkap(J, t0, t1):
    """Pulangan % setiap cabutan jalur rawak atas tingkap [t0, t1] (teks YYYY-MM-DD).

    Salinan logik `jalur_tingkap` dalam standard/banding_spus.py main() (fungsi bersarang, tidak boleh diimport):
    jalur berasas 1.0 pada buka sesi pertamanya; bagi lorong yang bermula lebih lewat (lorong beku), asas = ekuiti
    cabutan pada sesi terakhir SEBELUM t0. Bagi lorong yang bermula bersama jalur ini sama dengan "Persentil dalam
    jalur" `banding_jalur` portfolio_slot.py (RINGKASAN.md)."""
    out = []
    for _, g in J.groupby('benih'):
        g = g.sort_values('tarikh')
        sblm = g[g.tarikh < t0]
        asas = float(sblm.ekuiti.iloc[-1]) if len(sblm) else 1.0
        akhir = g[g.tarikh <= t1]
        if len(akhir) and asas > 0:
            out.append((float(akhir.ekuiti.iloc[-1]) / asas - 1) * 100)
    return np.array(out)


def _spus_tingkap(sp, t0, t1):
    """(pulangan %, MDD %) SPUS asas BUKA sesi t0 hingga TUTUP sesi t1 (peraturan laporan/BANDING_SPUS.md: lorong beli pada
    buka sesi pertama). sp = spus_siri(); (None, None) jika liputan tiada."""
    try:
        a, b = int(str(t0).replace('-', '')), int(str(t1).replace('-', ''))
    except (TypeError, ValueError):
        return None, None
    if not sp or a not in sp or b not in sp:
        return None, None
    asas = sp[a][0]
    if not asas:
        return None, None
    W = np.array([asas] + [sp[t][1] for t in sorted(sp) if a <= t <= b], float)
    return round((W[-1] / asas - 1) * 100, 2), round(100 * float((W / np.maximum.accumulate(W) - 1).min()), 2)


def portfolio_slot(dibina, folder=os.path.join(BS2, 'portfolio_slot'), spus=None):
    """prestasi/portfolio_slot: portfolio maya 10 slot (standard/portfolio_slot.py, daripada Lejar Penuh) untuk kad Eksperimen
    dalam tab Ringkasan dan panel Skor kaedah swing (gabungan beku). Portfolio tanpa fail dilangkau; None jika RS_10 belum dijana.
    Setiap portfolio: mula, sesi dan spy_pct tempoh sama (portfolio beku bermula pada mula_jejak).
    v172 (9 Nov 2026, keputusan pengguna; rekod sahaja): `jalur` = kuantil ekuiti terakhir rawak_jalur_ekuiti.csv (20 cabutan),
    setiap lorong `persentil` (% cabutan rawak di bawah lorong atas tingkap lorong itu, cara banding_spus.py) dan `spus_pct` /
    `spus_mdd_pct` (SPUS buka sesi mula -> tutup sesi terakhir; None jika liputan tiada). `spus` = spus_siri() jika None."""
    import portfolio_slot as PS
    out = {}
    J = None
    pj = os.path.join(folder, 'rawak_jalur_ekuiti.csv')
    if os.path.exists(pj):
        try:
            J = pd.read_csv(pj, dtype={'tarikh': str})
            if J.empty or not {'benih', 'tarikh', 'ekuiti'} <= set(J.columns):
                J = None
        except (OSError, ValueError):
            J = None
    sp = spus_siri() if spus is None else spus
    for k, nama in PS.PORTFOLIO.items():
        pe, pp = os.path.join(folder, f'{k}_ekuiti.csv'), os.path.join(folder, f'{k}_posisi.csv')
        if not (os.path.exists(pe) and os.path.exists(pp)):
            continue
        E, R = pd.read_csv(pe), pd.read_csv(pp)
        if E.empty and k not in PS.BEKU_JENIS:
            continue
        kel = R[R.status == 'Keluar']
        out[k] = dict(nama=f'{k}: {nama}', pulangan_pct=round(100 * (E.ekuiti.iloc[-1] - 1), 2) if len(E) else None,
                      mdd_pct=round(100 * PS.mdd(E.ekuiti), 2) if len(E) else None,
                      dipegang=int((R.status == 'Pegang').sum()), keluar=int(len(kel)),
                      menang_pct=round(100 * float((kel.untung_pct > 0).mean()), 1) if len(kel) else None,
                      mula=E.tarikh.iloc[0] if len(E) else None, sesi=int(len(E)),
                      spy_pct=round(100 * (float(E.spy.iloc[-1]) - 1), 2) if len(E) and pd.notna(E.spy.iloc[-1]) else None,
                      ekuiti=[[t, round(float(e), 5)] for t, e in zip(E.tarikh, E.ekuiti)],
                      posisi=json.loads(R.round(4).to_json(orient='records')))
        if len(E):
            t0, t1 = str(E.tarikh.iloc[0]), str(E.tarikh.iloc[-1])
            jp = _jalur_tingkap(J, t0, t1) if J is not None else np.array([])
            pul = 100 * (float(E.ekuiti.iloc[-1]) - 1)
            out[k]['persentil'] = round(100 * float((jp < pul).mean()), 1) if jp.size else None
            out[k]['spus_pct'], out[k]['spus_mdd_pct'] = _spus_tingkap(sp, t0, t1)
    rs = out.get('RS_10')
    if not rs or not rs['sesi']:
        return None
    jalur = None
    if J is not None:
        akhir = J[J.tarikh == J.tarikh.max()].ekuiti.to_numpy('float64')
        if akhir.size:
            jalur = dict(sesi=str(J.tarikh.max()), n=int(akhir.size), min=round(float(akhir.min()), 4),
                         p10=round(float(np.quantile(akhir, 0.10)), 4), median=round(float(np.median(akhir)), 4),
                         p90=round(float(np.quantile(akhir, 0.90)), 4), maks=round(float(akhir.max()), 4),
                         definisi='Ekuiti terakhir 20 cabutan RAWAK_10 berbenih berbeza (rawak_jalur_ekuiti.csv). Persentil lorong = '
                                  '% cabutan yang pulangannya di bawah lorong atas tingkap lorong itu (cara banding_spus.py; lorong '
                                  'beku bermula lewat diasaskan pada ekuiti cabutan sesi sebelum mulanya).')
    beku = None
    try:
        beku = json.load(open(os.path.join(BS2, 'data', 'analisis', 'gabungan_beku.json'), encoding='utf-8'))
    except (OSError, ValueError):
        pass
    return dict(dibina=dibina, mula=rs['mula'], sesi_terakhir=rs['ekuiti'][-1][0], sesi=rs['sesi'], spy_pct=rs['spy_pct'], portfolio=out,
                beku=beku, jalur=jalur,
                nota='Rekod sahaja (kajian/KAJIAN_PORTFOLIO.md). 10 slot x 10% ekuiti, satu posisi setiap saham. RS_10 = RS pasaran '
                     'tertinggi, RAWAK_10 = kawalan rawak (lorong 2). GABUNGAN_10 / TOP1_10 / RAWAK_KAEDAH_10 = gabungan kaedah beku '
                     '(data/analisis/gabungan_beku.json) lawan #1 sahaja lawan kaedah rawak, sejak mula_jejak. Dibina semula setiap malam oleh lejar.yml.')


def papertrade_f3(dibina, path=os.path.join(BS2, 'jejak_f3', 'ringkas.json')):
    """Dokumen db `papertrade/f3` daripada jejak_f3/ringkas.json; None jika tiada / rosak (gagal-lembut). Senarai dipegang
    dipotong supaya dokumen kekal di bawah had db."""
    try:
        d = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return None
    d['dibina'] = dibina
    while d.get('pegang') and bait(d) > HAD_DB - 2000:
        d['pegang'] = d['pegang'][:int(len(d['pegang']) * 0.8)]
        d['pegang_dipotong'] = True
    return d


def kuarantin_aktif(path=None, had=80):
    """harian/status.kuarantin: [{ticker, tarikh_mula, sebab}] baris data/harga/kuarantin.csv yang MASIH aktif
    (status terakhir bagi (ticker, tarikh_mula) = aktif; standard/kuarantin.py keadaan()). sebab dipotong ke `had` aksara.
    Gagal-lembut: [] jika fail tiada/rosak. Maklumat sahaja (kuarantin.py lepas = keputusan manusia)."""
    try:
        import kuarantin as KU
        d = KU.muat(path)
        K = KU.keadaan(d)
        out, dilihat = [], set()
        for r in d.itertuples():
            k = (r.ticker, r.tarikh_mula)
            if k in dilihat or K.get(k, ('',))[0] != 'aktif':
                continue
            dilihat.add(k)
            sebab = str(r.sebab or '').strip()
            out.append(dict(ticker=r.ticker, tarikh_mula=r.tarikh_mula,
                            sebab=sebab if len(sebab) <= had else sebab[:had - 1].rstrip() + '…'))
        return sorted(out, key=lambda x: (x['tarikh_mula'], x['ticker']))
    except Exception:  # noqa: BLE001
        return []


def keputusan_terbuka_db(path=None):
    """harian/status.keputusan_terbuka: [{tarikh, perkara}] baris `status == terbuka` koordinator/keputusan.csv melalui
    standard/koordinator.keputusan_terbuka() (tiada kesan sampingan pada import); `path` membaca CSV lain (ujian).
    Gagal-lembut: []. Ini maklumat KOORDINATOR, bukan keputusan kad skor."""
    try:
        if path is None:
            import koordinator as KO
            rows = KO.keputusan_terbuka()
        else:
            with open(path, encoding='utf-8') as f:
                rows = [r for r in csv.DictReader(f) if (r.get('status') or '').strip() == 'terbuka']
        return [dict(tarikh=(r.get('tarikh') or '').strip(), perkara=(r.get('perkara') or '').strip()) for r in rows]
    except Exception:  # noqa: BLE001
        return []


def sesi_stor(path=STATUS_HARGA):
    """Sesi terkini stor harga repo (status.json terkini.sesi, YYYYMMDD) sebagai YYYY-MM-DD; '' jika tiada.
    Sandaran tarikh data apabila status_harian.json tiada dalam folder (mod bayang: Actions menulis ke bayang/ sahaja)."""
    try:
        s = str(json.load(open(path, encoding='utf-8')).get('terkini', {}).get('sesi', ''))
    except (OSError, ValueError, AttributeError):
        return ''
    return f'{s[:4]}-{s[4:6]}-{s[6:8]}' if len(s) == 8 and s.isdigit() else ''


def _produksi_n(rd, ff, ii, bl, RV, reg):
    """94 kombinasi masuk x keluar yang DIPILIH untuk produksi.

    STATUS (semak sebelum mendakwa apa-apa): "produksi" di sini bermaksud DIPILIH dan
    SIAP, bukan sedang berjalan. Cetusan `schedule` GitHub Actions sentiasa berjalan dari
    cawangan LALAI, jadi imbasan malam hanya memasukkan kombinasi ini selepas kodnya
    digabung ke `main`. Medan `hidup` di bawah dikira daripada kandungan repo sebenar
    (bilangan fail kod/kaedah/<ID>.py yang ada), bukan ditulis tangan.

    Populasi ini BERBEZA daripada registry Nxx di atas dan tidak boleh dicampur:
    registry = katalog peraturan (263 baris, tidak didagangkan); produksi = kombinasi
    `masuk`+`keluar` yang lulus empat syarat pradaftar SPEC_GRID_PENUH.md pada grid
    penuh 1,495 sel dengan penyebut BH-FDR jujur m=1,495, dan yang kodnya ADA dalam
    kod/kaedah/. Sumber: REVERSE/jejak_semua.csv + REVERSE/grid_penuh.csv.

    Corong dikira daripada CSV, bukan ditulis tangan, supaya ia tidak boleh hanyut.
    PENTING: s1/s2/s3 ialah syarat BEBAS yang mesti lulus SERENTAK. Kiraan bersarang
    (688 -> 313) dan kiraan berasingan (s2 sendiri 461) ialah dua perkara berbeza;
    kedua-duanya dilaporkan supaya bar corong tidak boleh dibaca salah.
    """
    J, G = rd(os.path.join(RV, 'jejak_semua.csv')), rd(os.path.join(RV, 'grid_penuh.csv'))
    if not J or not G:
        return None
    # STATUS DIKIRA, BUKAN DITULIS. Panel pernah mendakwa "diimbas setiap malam sejak
    # 2 Nov 2026" sementara `main` tiada satu pun modul Nxx dan Papertrade C tiada satu
    # pun posisi Nxx. Dakwaan prosa hanyut; kiraan tidak. `kod` = modul yang ADA,
    # `posisi` = posisi Nxx dalam Papertrade C, `lejar` = baris Nxx dalam Lejar Penuh.
    # Halaman menyatakan status daripada ketiga-tiga nombor ini sahaja.
    import glob as _glob
    import re as _re
    hidup = {x['masuk'] + x['keluar'] for x in J}
    kod = sum(1 for i in hidup
              if os.path.exists(os.path.join(BS2, 'kod', 'kaedah', i + '.py')))

    # medan: `id_kaedah` (Lejar), `kaedah` (claude*.csv), `id`. Sebelum 6 Nov 2026 `id_kaedah` tiada
    # di sini dan corak Lejar ('lejar', '*.csv') tidak masuk ke `tutup/`, jadi panel Produksi
    # melapor "0 baris Lejar" sedangkan Lejar ada 38,204 baris Nxx (audit dashboard v154 pepijat #1).
    def _kira(pola, medan=('id_kaedah', 'kaedah', 'id')):
        n = 0
        for f in sorted(_glob.glob(os.path.join(BS2, *pola))):
            for r in rd(f):
                k = next((r[m] for m in medan if r.get(m)), '')
                if _re.match(r'^N\d', str(k)):
                    n += 1
        return n

    posisi = _kira(('papertrade', 'claude*.csv'))
    lejar_n = _kira(('lejar', 'terbuka.csv')) + _kira(('lejar', 'tutup', '*.csv'))
    B = lambda x, k: x.get(k) == 'True'
    n1 = sum(1 for x in G if B(x, 's1_mutlak'))
    n12 = sum(1 for x in G if B(x, 's1_mutlak') and B(x, 's2_lift'))
    n123 = sum(1 for x in G if B(x, 's123'))
    nfdr = sum(1 for x in G if B(x, 'lulus'))
    s2_sendiri = sum(1 for x in G if B(x, 's2_lift'))
    s3_sendiri = sum(1 for x in G if B(x, 's3_n'))
    lulus = [x for x in G if B(x, 'lulus')]
    hidup = {(x['masuk'], x['keluar']) for x in J}
    buang = [x for x in lulus if (x['masuk'], x['keluar']) not in hidup]
    kl_hidup = {x['keluar'] for x in J}
    b_keluar = [x for x in buang if x['keluar'] not in kl_hidup]
    b_rs = [x for x in buang if x['keluar'] in kl_hidup]
    kira = {}
    for x in J:
        kira[x['keluar']] = kira.get(x['keluar'], 0) + 1
    kel = {}
    for x in J:
        kel[x['keluarga']] = kel.get(x['keluarga'], 0) + 1
    # Nama dan peraturan MASUK TIDAK diulang di sini: ia sudah ada sekali dalam `rows`
    # (registry, satu sumber kebenaran standard/registry_n.py) dan dashboard mencarinya
    # ikut `masuk`. Mengulangnya 94 kali menambah ~12 KB pada dokumen yang hadnya 256 KB,
    # dan mewujudkan dua salinan peraturan yang sama yang boleh hanyut berasingan.
    # Lajur `peraturan` dalam jejak_semua.csv ialah peraturan KELUAR, bukan masuk, jadi ia
    # dinamakan `keluar_aturan` supaya tiada sesiapa membacanya sebagai peraturan masuk.
    hil = sorted({x['masuk'] for x in J} - {x['id'] for x in reg})
    baris = [dict(
        pangkat=ii(x.get('pangkat')), id=x['masuk'] + x['keluar'], masuk=x['masuk'],
        keluar=x['keluar'], kel=x.get('keluarga'), keluar_aturan=x.get('peraturan'),
        jangkaan=ff(x.get('jangkaan_tahan')), jangkaan_latih=ff(x.get('jangkaan_latih')),
        lift=ff(x.get('lift_tahan')), lift_latih=ff(x.get('lift_latih')),
        n=ii(x.get('n_tahan')), menang=ff(x.get('menang'), 1),
        untung=ff(x.get('untung'), 2), rugi=ff(x.get('rugi'), 2),
        tanpa5=ff(x.get('tanpa5_tahan')), p=ff(x.get('p'), 6)) for x in J]
    pos = [r for r in baris if (r['tanpa5'] or 0) > 0]
    return dict(
        bil=len(J), sel=len(G), masuk_unik=len({x['masuk'] for x in J}),
        hilang_registry=hil,
        kod=kod, posisi=posisi, lejar=lejar_n,
        berjalan=bool(posisi or lejar_n),
        keluar=sorted(kira.items(), key=lambda kv: -kv[1]),
        keluarga=sorted(kel.items(), key=lambda kv: -kv[1]),
        corong=[dict(g='Sel grid penuh (65 masuk x 23 keluar)', n=len(G), sendiri=None),
                dict(g='S1 jangkaan mutlak > 0 pada KEDUA-DUA tingkap', n=n1, sendiri=n1),
                dict(g='+ S2 lift > 0 pada KEDUA-DUA tingkap', n=n12, sendiri=s2_sendiri),
                dict(g='+ S3 n_tahan >= 200', n=n123, sendiri=s3_sendiri),
                dict(g='+ S4 BH-FDR q <= 0.05, penyebut m = ' + str(len(G)),
                     n=nfdr, sendiri=nfdr),
                dict(g='- keluar yang enjin tidak boleh laksana', n=nfdr - len(b_keluar),
                     sendiri=None),
                dict(g='- masuk yang perlukan RS (N69, N70, N120)',
                     n=nfdr - len(buang), sendiri=None)],
        buang_keluar=len(b_keluar), buang_rs=len(b_rs),
        keluar_buang=sorted({x['keluar'] for x in b_keluar}),
        tanpa5_positif=len(pos),
        tanpa5_x13=sum(1 for r in pos if r['keluar'] == 'X13'),
        baris=baris,
        status=('Modul kod ' + str(kod) + '/' + str(len(J)) + ' ADA dalam repo ini, '
                'tetapi ' + ('ada ' + str(posisi) + ' posisi Papertrade C dan ' +
                             str(lejar_n) + ' baris Lejar'
                             if (posisi or lejar_n) else
                             'SIFAR posisi Papertrade C dan SIFAR baris Lejar Penuh') +
                '. Cetusan `schedule` GitHub Actions sentiasa berjalan dari cawangan '
                'LALAI, jadi kombinasi ini hanya masuk imbasan malam selepas kodnya '
                'DIGABUNG ke cawangan itu. Sehingga jurang itu ditutup, "produksi" '
                'bermaksud DIPILIH dan DISAHKAN hujung-ke-hujung, bukan sedang berjalan '
                '- dan nombor ini dikira daripada kandungan repo, bukan ditulis tangan, '
                'supaya ia tidak boleh hanyut daripada kebenaran.'),
        nota='Setiap ID ialah KOMBINASI masuk+keluar (cth N19X13), bukan kaedah berdiri '
             'sendiri: masuk yang sama dengan keluar berbeza ialah baris berbeza, dan '
             'grid penuh mengukur bahawa keluar yang salah MENYEMBUNYIKAN masuk yang '
             'terbaik - N124 x X15 (+16.127%, sel terbaik dalam seluruh kajian) GAGAL '
             'gate dalam grid jarang kerana N124 hanya pernah diuji pada X1-X4. '
             'Konfigurasi sama bagi kesemua 94: cara C01 beli buka esok, TIADA henti '
             '(stop = NaN, jadi kecacatan henti hari-0 mustahil secara struktur), TIADA '
             'sasaran, TMAX 126 bar, rank U14 momentum 12-1, lorong 2 Chandelier 4xATR14 '
             'kekal automatik seperti semua posisi lain.',
        had='HAD WAJIB. (1) Ini jangkaan SETIAP DAGANGAN pada tingkap TAHAN 2020-2025, '
            'BUKAN prestasi portfolio: ujian portfolio 8/40 slot lawan SPUS memberi 0/36 '
            'lulus (CAGR 9.3-16.1%, MDD -22% hingga -63% lawan SPUS +17.95%/-26.82%), '
            'jadi ini kohort setiap dagangan dan T4 (SPUS + tunai) kekal cadangan modal. '
            '(2) tanpa5 POSITIF hanya pada ' + str(len(pos)) + ' daripada ' +
            str(len(J)) + ', jadi kelebihan yang lain '
            'hidup dalam ekor kanan dan SETUP.md terpakai sepenuhnya kepada mereka. '
            '(3) N124 latih +3.064 lawan tahan +16.127 = jurang 5x; jangan saiz ia '
            'seperti +16%. (4) Alam A02 tiada saham delist. (5) Kohort akan dilabel '
            'BELUM CUKUP 3-6 bulan kerana pegangan median 36-64 hari.',
    )


def kaedah_n(dibina):
    """Dokumen kaedah_n/papan: registry Nxx (262 baris, 11 paksi) + hasil 371 ujian dipradaftar.

    Sumber: data/registry_N.csv (satu sumber kebenaran = standard/registry_n.py) dan empat CSV
    keputusan dalam REVERSE/ (nxx, nxx_keluar, gabungan, silang_akhir). Rekod kajian sahaja;
    bukan isyarat beli. Tab "Kaedah N" dalam dashboard membacanya.
    """
    import csv as _csv
    akar = os.path.dirname(BS2)

    def rd(p_):
        return list(_csv.DictReader(open(p_, encoding='utf-8'))) if os.path.exists(p_) else []

    def ff(x, d=3):
        try:
            return round(float(x), d)
        except (TypeError, ValueError):
            return None

    def ii(x):
        try:
            return int(float(x))
        except (TypeError, ValueError):
            return None

    def bl(x):
        return str(x) == 'True'

    KEL = ['MA', 'RSI', 'BB', 'TREND', 'PECAH', 'VOLUM', 'UNDUR', 'KETAT', 'ADX', 'VWAP',
           'POLA', 'KEKUATAN', 'OSILATOR', 'KALENDAR', 'REJIM', 'LILIN']
    RV = os.path.join(akar, 'REVERSE')
    reg = rd(os.path.join(BS2, 'data', 'registry_N.csv'))
    if not reg:
        return None
    A, B = rd(os.path.join(RV, 'nxx.csv')), rd(os.path.join(RV, 'nxx_keluar.csv'))
    G, X = rd(os.path.join(RV, 'gabungan.csv')), rd(os.path.join(RV, 'silang_akhir.csv'))
    best = {}
    for r in A:
        nm = r.get('masuk', '')
        if nm == 'N01_semak':
            continue
        key = nm[:4] if nm.startswith('N104') else nm
        lt = ff(r.get('lift_tahan'))
        if lt is None:
            continue
        cur = best.get(key)
        if cur is None or lt > cur['lift_tahan']:
            best[key] = dict(keluar=r.get('keluar'), lift_latih=ff(r.get('lift_latih')),
                             lift_tahan=lt, jangkaan=ff(r.get('jangkaan_tahan')),
                             n=ii(r.get('n_tahan')), menang=ff(r.get('menang'), 1),
                             tanpa5=ff(r.get('tanpa5_tahan')), p=ff(r.get('p'), 6),
                             g1=bl(r.get('gate1')), g2=bl(r.get('gate2')))
    rows = []
    for x in reg:
        d = dict(id=x['id'], paksi='MASUK' if x['keluarga'] in KEL else x['keluarga'],
                 kel=x['keluarga'], nama=x['nama'], aturan=x['masuk'] or x['nama'],
                 sumber=x['sumber'], plat=x['platform'], status=x['status'])
        if x['id'] in best:
            d['hasil'] = best[x['id']]
        rows.append(d)
    UJ = _ujian_n(A, B, G, X, rd(os.path.join(RV, 'portfolio_n_ringkas.csv')),
                  rd(os.path.join(RV, 'cara.csv')),
                  rd(os.path.join(RV, 'portfolio_94_ringkas.csv')),
                  rd(os.path.join(RV, 'cara_keluar_94.csv')), ff, ii, bl)
    return dict(
        dibina=dibina,
        nota='TIGA populasi dalam tab ini, unitnya BERBEZA dan ia TIDAK boleh dicampur. '
             '(1) PRODUKSI: 94 kombinasi masuk x keluar yang DIPILIH pada 2 Nov 2026 '
             'daripada grid penuh 1,495 sel dengan penyebut BH-FDR jujur - "produksi" '
             'bermaksud dipilih dan siap, dan ia hanya masuk imbasan malam selepas '
             'kodnya digabung ke cawangan lalai. '
             '(2) REGISTRY: 263 baris merentas 11 paksi (MASUK, KELUAR, CARA, URUTAN, '
             'GABUNGAN, SAIZ, ALAM, PEGANG, IMBANG, KORELASI, INSTRUMEN) - katalog '
             'peraturan, BUKAN isyarat beli. (3) KAJIAN: (a) 413 ujian '
             'setiap-dagangan - NXX.md (280), NXX_KELUAR.md (69), GABUNGAN.md (14), '
             'SILANG_AKHIR.md (8), PORTFOLIO_N.md (36), CARA.md (6), daripadanya 10 lulus '
             'gate akhir; (b) 724 konfigurasi portfolio dalam baris gilir E1-E6 '
             '(PEGANG_SLOT, ALAM, INSTRUMEN, KELUAR_PORTFOLIO, KORELASI, HIERARKI) atas '
             '6,994 larian, daripadanya 161 lulus pulangan, 24 lulus risiko, dan SIFAR '
             'lulus kedua-duanya. Baris gilir ditutup 31 Okt 2026: BERHENTI-TUTUP, lihat '
             'REVERSE/KEPUTUSAN_AKHIR.md. Setiap spec DAN kod dikomit sebelum keputusan '
             'dilihat. Nombor kajian di bawah ialah REKOD KAJIAN, bukan isyarat beli; '
             'hanya 94 kombinasi dalam panel PRODUKSI yang benar-benar membeli.',
        rows=rows,
        gate=dict(A=dict(ujian=280, g1=52, g2=7, g3=0), B=dict(ujian=69, g1=24, g2=0, g3=0),
                  GAB=dict(ujian=14, g1=13, g2=8, g3=2), SX=dict(ujian=8, g1=8, g2=8, g3=8)),
        # Dua pradaftar 31 Okt 2026 dengan gate TERSENDIRI, jadi diasingkan daripada jadual
        # gate1/2/3 di atas (REVERSE/PORTFOLIO_N.md, REVERSE/CARA.md).
        port=dict(ujian=36, larian=264, P1=3, P2=6, P3=15, P4=1, lulus=0,
                  spus_cagr=17.95, spus_mdd=-26.82, spus_nisbah=0.669,
                  baris=[dict(k='GB02_atau4 · 40 slot · X15 · U02', cagr=29.28, mdd=-56.51,
                              nisbah=0.52, dedah=94.4, nb=1, p5=None, p95=None),
                         dict(k='GB02_atau3 · 40 slot · X13 · U01', cagr=13.92, mdd=-38.38,
                              nisbah=0.36, dedah=81.6, nb=20, p5=7.21, p95=21.16),
                         dict(k='GB02_atau3 · 8 slot · X13 · U01', cagr=9.40, mdd=-44.82,
                              nisbah=0.21, dedah=82.8, nb=20, p5=1.14, p95=24.45),
                         dict(k='RAWAK · 8 slot · X15 · U08 (tiada isyarat)', cagr=11.19,
                              mdd=-12.14, nisbah=0.92, dedah=98.9, nb=1, p5=None, p95=None)],
                  diambil=[dict(k='populasi penuh', n=195681, min=8.541, menang=64.2,
                                pegang=None, tanpa5=2.858),
                           dict(k='diambil, 8 slot', n=674, min=8.015, menang=67.1,
                                pegang=84.9, tanpa5=1.558),
                           dict(k='diambil, 40 slot', n=3495, min=7.483, menang=63.5,
                                pegang=81.5, tanpa5=1.140)]),
        cara=dict(ujian=6, C1=0, C2=0, C3=4, lulus=0,
                  baris=[dict(k='C01', n='pasaran buka esok (asas repo)', isi=100.0,
                              sig=8.540, isian=8.541, menang=64.2, tanpa5=2.858, h0=0),
                         dict(k='C02', n='buy-stop tinggi20 x1.002, 5 bar', isi=13.3,
                              sig=0.682, isian=5.119, menang=65.8, tanpa5=-0.180, h0=0),
                         dict(k='C03', n='buy-limit -1.5%, 3 bar', isi=72.2,
                              sig=7.227, isian=10.011, menang=64.6, tanpa5=3.945, h0=0),
                         dict(k='C04', n='buy-limit -1.0%, 3 bar', isi=79.0,
                              sig=7.429, isian=9.408, menang=64.5, tanpa5=3.577, h0=0),
                         dict(k='C05', n='OCO -2% / +2%, 5 bar', isi=98.0,
                              sig=8.044, isian=8.208, menang=63.7, tanpa5=2.563, h0=0),
                         dict(k='C06', n='bracket +6% / -3%', isi=100.0,
                              sig=-0.591, isian=-0.591, menang=32.9, tanpa5=-0.985,
                              h0=65240)]),
        keluar=[dict(keluar=r['keluar'], peraturan=r.get('peraturan'),
                     jangkaan=ff(r.get('jangkaan_tahan')), menang=ff(r.get('menang'), 1),
                     n=ii(r.get('n_tahan'))) for r in B if r.get('masuk') == 'ASAS'],
        gabungan=[dict(konfig=r['konfig'], lift_latih=ff(r.get('lift_latih')),
                       lift_tahan=ff(r.get('lift_tahan')), jangkaan=ff(r.get('jangkaan_tahan')),
                       menang=ff(r.get('menang'), 1), tanpa5=ff(r.get('tanpa5_tahan')),
                       p=ff(r.get('p'), 6), n=ii(r.get('n_tahan')), g3=bl(r.get('gate3')))
                  for r in G],
        silang=[dict(masuk=r['masuk'], keluar=r['keluar'], lift_latih=ff(r.get('lift_latih')),
                     lift_tahan=ff(r.get('lift_tahan')), jangkaan=ff(r.get('jangkaan_tahan')),
                     menang=ff(r.get('menang'), 1), untung=ff(r.get('untung'), 2),
                     rugi=ff(r.get('rugi'), 2), tanpa5=ff(r.get('tanpa5')),
                     asas5=ff(r.get('asas5')), p=ff(r.get('p'), 6), n=ii(r.get('n_tahan')),
                     g3=bl(r.get('gate3'))) for r in X],
        produksi=_produksi_n(rd, ff, ii, bl, RV, reg),
        perlu=_perlu_kelas(RV),
        tarik=TARIK_N,
        ujian=UJ,
        skor=_skor_n(UJ),
        giliran=_giliran(rd, ff, ii),
        akhir=dict(
            status='BERHENTI-TUTUP',
            konfig=724, larian=6994, P1=161, P2=24, P3=215, P4=45, T1=0, T3=0,
            spus_cagr=17.95, spus_mdd=-26.82,
            ayat='Set konfigurasi yang RISIKONYA boleh diterima dan set yang PULANGANNYA '
                 'mencukupi tidak pernah bertindih, dan jurangnya boleh diukur. 24 '
                 'konfigurasi melepasi P2; CAGR tertinggi antara kesemuanya ialah 13.55% '
                 'sedangkan SPUS memerlukan > 17.95% - jurang 4.40 mata. 161 melepasi P1; '
                 'tiada satu pun melepasi P2. Dan 22 daripada 24 yang risikonya boleh '
                 'diterima memakai masuk RAWAK, iaitu tiada isyarat langsung.',
            sebab='Portfolio ekuiti panjang-sahaja yang 100% melabur tidak boleh mempunyai '
                  'MDD lebih cetek daripada indeks ekuiti melainkan ia memegang tunai - '
                  'dan memegang tunai ialah T4. Enam mekanik bebas mengesahkannya.',
            dapatan=[
                'Keluar jauh lebih penting daripada masuk (sebaran 4.997 mata lawan lift '
                'masuk terbaik 0.392), dan keluar peringkat PORTFOLIO lebih penting lagi: '
                '+47.44% lawan +21.01% pada alam sama, kekal +34.78% selepas pembetulan '
                'titik-masa.',
                'Jangan tapis sehingga kolam calon runtuh - tetapi saringan BERDIRI '
                'membantu. Pintu harian (7.7-21.8 calon/sesi) memusnahkan pemeringkat '
                '(jurang 37.6 mata); saringan berdiri (102-326) memperbaiki kedua-dua '
                'paksi. Peraturan: kolam calon >= ~10x bilangan slot.',
                'Had industri ialah lever RISIKO yang hampir percuma. Dakwaan dwi-arah '
                'asal DITARIK BALIK 1 Nov 2026 oleh semakan luar sampel: kaki CAGR tidak '
                'bertahan (+1.65 pada 2020-2025 menjadi -0.19 pada 2012-2019) tetapi kaki '
                'MDD bertahan (+1.60 dan +1.12, mencetek pada 83.3% sel latih). Semakan '
                'semula dengan ujian tanda berpasangan menajamkannya: +1.65 itu TIDAK '
                'PERNAH signifikan walaupun dalam tingkapnya sendiri (16/24 sel, p=0.152), '
                'manakala kaki MDD MELEPASI BH-FDR luar sampel (20/23 sel, p=0.0005). '
                'Tanpa had, 6 daripada 8 slot boleh berada dalam satu industri.',
                'Masalah ekor ialah sifat ALAM, bukan hukum pasaran: 5% teratas membawa '
                '101.67% jumlah pulangan pada alam 3,260 nama, 47.92% pada 214 nama, dan '
                'tanpa5 POSITIF pada 8/8 sel bakul sektor.',
                'Volatiliti rendah ialah lever MDD terbesar dan paling KUKUH dalam '
                'kajian: MDD mencetek pada 12/12 sel dalam KEDUA-DUA tingkap (p=0.0005 '
                'setiap satu, melepasi FDR), +22.09 mata dalam tahan dan +18.62 dalam '
                'latih. Harganya bergantung TINGKAP: kos CAGR -17.47 mata dalam 2020-2025 '
                'tetapi TEPAT NOL dalam 2012-2019 (6/12 sel, p=1.000), jadi "pertukaran '
                'tulen" ialah sifat 2020-2025 sahaja.',
                'SEMAKAN LUAR SAMPEL 1 Nov 2026: saringan berdiri DISAHKAN tetapi '
                'magnitudnya runtuh (A2 +4.26 menjadi +0.64 mata CAGR). Yang bertahan '
                'ialah ARAH dan peraturan kolam, bukan nombor. Setiap kesan MDD dalam '
                'E1-E4 masih tingkap TAHAN sahaja.',
                'AYAT TUNGGAL SELEPAS SEMAKAN LUAR SAMPEL: daripada 28 kesan pembinaan '
                'yang diuji dengan ujian tanda berpasangan, 8 melepasi BH-FDR, 3 '
                'daripadanya luar sampel, dan KESEMUA 3 ialah kesan MDD. SIFAR kesan CAGR '
                'luar sampel melepasi FDR. Lever pembinaan menggerakkan RISIKO, bukan '
                'PULANGAN - dan itu kini benar pada dua tingkap dengan kawalan pelbagai '
                'ujian, bukan satu.'],
            t4=[dict(berat=100, cagr=17.95, mdd=-26.82),
                dict(berat=60, cagr=10.87, mdd=-16.62),
                dict(berat=40, cagr=7.27, mdd=-11.25),
                dict(berat=30, cagr=5.46, mdd=-8.50)],
            t4_nota='SISTEM.md mengukur nisbah CAGR/|MDD| campuran SPUS+tunai hampir '
                    'PEMALAR 0.642-0.669 merentas setiap berat, jadi tiada titik optimum '
                    'untuk dicari. Pilihan berat bukan soalan data - ia soalan toleransi '
                    'drawdown, dan itu keputusan pengguna. Diimbang bulanan; baki dalam '
                    'TUNAI, bukan bon.',
            priori=dict(betul=15, separa=3, salah=13)),
        metrik=METRIK_N,
    )


# Baris gilir E1-E6 (REVERSE/STRATEGI.md §4). Medan naratif ditulis tangan kerana ia
# DAPATAN, bukan agregat; kiraan gate dikira daripada CSV supaya ia tidak boleh hanyut.
GILIRAN = [
    dict(id='E1', nama='PEGANG x SLOT', alam='AL01', fail='pegang_slot_ringkas.csv',
         konfig=320, larian=3360, spec='SPEC_PEGANG_SLOT.md', lap='PEGANG_SLOT.md',
         khusus='Had pegangan 42 bar mengalahkan "tiada had" pada 72/128 sel; '
                'puncak +39.24% lawan +12.09% = +27.15 mata.',
         dapatan='SZ10 DITOLAK: lengkung slot memuncak pada 80-160 dan MEROSOT; kolam '
                 'penuh memberi 9.19-16.71%. Hingar pemilihan pada sel terbaik 42.8 mata '
                 'merentas 20 benih - jalur mengecil kepada 16.3 mata pada 160 slot, jadi '
                 'menambah slot membeli KEBOLEHPERCAYAAN bukan pulangan.', cabang='E2'),
    dict(id='E2', nama='ALAM AL02', alam='AL02', fail='alam_ringkas.csv', tapis='AL02',
         konfig=160, larian=1680, spec='SPEC_ALAM.md', lap='ALAM.md',
         khusus='Gate (a) isyarat > kawalan LULUS 46.2%; gate (b) had pegangan merentas '
                'alam GAGAL 27.5% — gabungan yang spec TIDAK liputi, jadi cabang ke E3 '
                'ialah keputusan pengguna, bukan keputusan yang pradaftar benarkan.',
         dapatan='Masalah EKOR ialah sifat ALAM, bukan hukum pasaran: 5% teratas membawa '
                 '101.67% jumlah pulangan pada alam a02 luas (95% lain NEGATIF bersih) '
                 'lawan 47.92% pada SPUS, dan tanpa5 +2.682% - POSITIF buat kali pertama '
                 'dalam kajian. HAD: keahlian SPUS semasa menghasilkan tepat kesan ini.',
         cabang='E3'),
    dict(id='E3', nama='INSTRUMEN IS02 bakul sektor', alam='AL02',
         fail='instrumen_ringkas.csv', konfig=40, larian=230,
         spec='SPEC_INSTRUMEN.md', lap='INSTRUMEN.md',
         khusus='E3 mengesahkan hipotesis SETUP.md: tanpa5 bakul POSITIF pada 8/8 sel '
                '(+0.55% hingga +4.77%, tertinggi dalam kajian) lawan 0/598 setup saham.',
         dapatan='Kepelbagaian merentas ekor MEMANG membetulkan masalah ekor - tetapi '
                 'masalah BERPINDAH kepada drawdown. Hanya U14 momentum 12-1 mengalahkan '
                 'kawalan (5/8); U11 dan U03 Clenow 0/8. Memegang bakul Electronic '
                 'Technology SAHAJA memberi +32.67%, mengalahkan setiap putaran.',
         cabang='E4'),
    dict(id='E4', nama='KELUAR portfolio X31/X32', alam='AL02',
         fail='keluar_portfolio_ringkas.csv', konfig=48, larian=276,
         spec='SPEC_KELUAR_PORTFOLIO.md', lap='KELUAR_PORTFOLIO.md',
         khusus='E4a LULUS: keluar peringkat portfolio mengalahkan keluar setiap posisi '
                'terbaik pada alam SAMA, +47.44% lawan +21.01%.',
         dapatan='PEMALSUAN: konfigurasi sama memberi +9.65%/-91.50% pada alam penuh dan '
                 '+34.78%/-68.80% pada 214 teratas TITIK-MASA. Pulangan separa bertahan; '
                 'risiko TIDAK - 30.9 mata kelebihan MDD AL02 ialah survivorship. Isyarat '
                 'masuk MEROSAKKAN putaran berpangkat: RAWAK +47.44% lulus P3, '
                 'GB02_atau3 +24.04% GAGAL P3.', cabang='E5'),
    dict(id='E5', nama='KORELASI KR03 had industri', alam='AL04 titik-masa',
         fail='korelasi_ringkas.csv', konfig=96, larian=1008,
         spec='SPEC_KORELASI.md', lap='KORELASI.md',
         khusus='E5a LULUS kedua-dua bahagian: had mencetekkan MDD pada 56.9% sel DAN '
                'menaikkan nisbah pada 52/72 sel.',
         dapatan='Had industri BUKAN pertukaran. Had 1 memperbaiki KEDUA-DUA paksi: '
                 '+1.65 mata CAGR DAN +1.60 mata MDD lebih cetek. Mekanisme: tanpa had, '
                 '6 daripada 8 slot boleh berada dalam SATU industri, jadi "8 slot" '
                 'sebenarnya ~3 taruhan. Dapatan E4 berulang lebih kuat: jurang RAWAK '
                 'lawan GB02 ialah 37.6 mata.', cabang='E6'),
    dict(id='E6', nama='GABUNGAN GB07 hierarki', alam='AL04 titik-masa',
         fail='hierarki_ringkas.csv', konfig=60, larian=440,
         spec='SPEC_HIERARKI.md', lap='HIERARKI.md',
         khusus='E6a LULUS: 19/48 sel saringan BERDIRI mengalahkan asas pada KEDUA-DUA '
                'paksi.',
         dapatan='Menapis tidak buruk - menapis sehingga JARANG yang buruk. Pintu masuk '
                 'HARIAN beri 7.7-21.8 calon/sesi (kolam lebih kecil daripada slot) dan '
                 'memusnahkan pemeringkat; saringan BERDIRI beri 102-326 (kolam 13-41x '
                 'slot) dan memperbaiki kedua-dua paksi. PERATURAN: kekalkan kolam calon '
                 '>= ~10x bilangan slot. A4 separuh ATR% rendah beri lever MDD TERBESAR '
                 'dalam kajian (+22.09 mata) tetapi -17.47 mata CAGR = pertukaran tulen.',
         cabang='BERHENTI-TUTUP'),
]


def _giliran(rd, ff, ii):
    """Satu baris setiap eksperimen baris gilir, kiraan gate dikira daripada CSV."""
    akar = os.path.dirname(BS2)
    out = []
    for g in GILIRAN:
        R = rd(os.path.join(akar, 'REVERSE', g['fail']))
        if g.get('tapis'):
            R = [r for r in R if str(r.get('alam')) == g['tapis']]
        d = dict({k: v for k, v in g.items() if k not in ('fail', 'tapis')},
                 sedia=bool(R))
        if R:
            def kira(k):
                return sum(1 for r in R if str(r.get(k)) == 'True')
            t1 = sum(1 for r in R
                     if (ff(r.get('cagr')) or -9e9) > 17.95
                     and (ff(r.get('mdd')) or -9e9) >= -26.82)
            t3 = sum(1 for r in R
                     if (ff(r.get('cagr')) or -9e9) >= 15.0
                     and (ff(r.get('mdd')) or -9e9) >= -15.0)
            cg = [ff(r.get('cagr')) for r in R if ff(r.get('cagr')) is not None]
            md = [ff(r.get('mdd')) for r in R if ff(r.get('mdd')) is not None]
            d.update(n=len(R), t1=t1, t3=t3, P1=kira('P1'), P2=kira('P2'),
                     P3=kira('P3'), P4=kira('P4'),
                     cagr_maks=max(cg) if cg else None,
                     mdd_cetek=max(md) if md else None)
        out.append(d)
    return out


# Nama tiga lajur metrik bagi setiap pradaftar. Diangkat ke sini, bukan diulang pada
# setiap baris: unitnya berbeza antara pradaftar dan papan mesti menamakannya, tetapi
# mengulang rentetan yang sama 422 kali memakan ~21 KB daripada had dokumen db.
# Penarikan balik 1 Nov 2026 (REVERSE/AUDIT_JEJAK_N.md). Dipaparkan pada panel yang
# menunjukkan nombor yang ditarik, supaya nombor lama tidak boleh dibaca sebagai dakwaan
# hidup. Nombor itu DIKEKALKAN, bukan dibuang: ia rekod apa yang pernah didakwa.
TARIK_N = dict(
    tarikh='1 Nov 2026',
    fail='REVERSE/AUDIT_JEJAK_N.md',
    tajuk='Dakwaan "silang akhir 8/8 lulus semua gate" DITARIK BALIK',
    sebab='Penyebut BH-FDR dalam step21_silang_akhir.py ialah M_PRADAFTAR = 8 sedangkan '
          'step18 guna 358 dan step19 guna 349. Dengan 8 baris, ambang BH = 0.05 x 8/8 = '
          '0.05, iaitu p < 0.05 TANPA sebarang pembetulan pelbagai ujian. Pada panel yang '
          'SAMA, N19 x X13 p=0.003576 direkod gate2 GAGAL (dinilai pada m=349) sementara '
          'GB02_atau3 x X13 p=0.006803 direkod gate2 LULUS (dinilai pada m=8) - p yang '
          'lebih BESAR lulus kerana penyebutnya lebih kecil. gate3 juga dilonggarkan '
          'daripada "tanpa5 > 0" kepada "tanpa5 > asas5" selepas spec ditulis.',
    salah=['"satu-satunya yang lulus gate0-gate3" SALAH: 8 daripada 12 baris lulus.',
           '"satu-satunya dengan tanpa5 positif" SALAH: GB02_atau4 +2.8825 lebih tinggi, '
           'dan ASAS sendiri +0.9118.',
           'GB02_atau3 x X13 berpangkat 7 daripada 1,496 dalam grid penuh dan dikalahkan '
           'oleh DUA kaki tunggalnya sendiri - kesatuan MENCAIRKAN, bukan menambah.',
           'N19 x X13 jangkaan +11.2855% dan p 0.003576 LEBIH BAIK daripada konfigurasi '
           'yang dihantar ke produksi pada 1 Nov.'],
    bersih='Lapisan terjemahan kekal BERSIH: 22 lajur + 20 topeng bit-identik dengan '
           'kajian, tiada kebocoran masa hadapan, dan stop = NaN benar-benar bermakna '
           'tiada henti. Yang cacat ialah PENYEBUT statistik, bukan kodnya.',
    ganti='Digantikan 2 Nov 2026 oleh grid penuh 1,495 sel dengan penyebut jujur '
          'm = 1,495 (REVERSE/SPEC_GRID_PENUH.md, dikomit sebelum larian). Kajian ruang '
          'MASUK tidak memberi sokongan bertahan-FDR kepada MANA-MANA konfigurasi apabila '
          'penyebut merangkumi carian yang menghasilkannya, jadi 94 kombinasi produksi '
          'ialah UJIAN PERTAMA yang jujur - bukan pengesahan kelebihan yang sudah diukur.',
)

def _perlu_kelas(RV):
    """Peta token PERLU -> kelas diaudit, daripada REVERSE/audit_perlu.json.

    Lencana `PERLU:<x>` pada papan registry membaca seperti "belum diuji, nanti kita uji",
    sedangkan ia bermaksud ujian itu tidak boleh dijalankan langsung. Pengguna bertanya
    tepat soalan itu pada 2 Nov 2026. Audit (REVERSE/AUDIT_PERLU.md) mengasingkan EMPAT
    perkara berbeza yang satu label itu campurkan, jadi papan kini menunjukkan YANG MANA.

    Satu peta token (68 entri), bukan medan setiap baris: 99 baris berkongsi 68 token, jadi
    peta lebih kecil dan halaman mencarinya daripada rentetan status yang sudah ada.
    """
    p = os.path.join(RV, 'audit_perlu.json')
    if not os.path.exists(p):
        return None
    with open(p, encoding='utf-8') as f:
        A = json.load(f)
    return {t['token']: [t['kelas_akhir'], t.get('baris_kod') or 0]
            for t in A.get('token', [])}


METRIK_N = {
    'A': ['lift latih', 'lift tahan', 'jangkaan'],
    'B': ['lift latih', 'lift tahan', 'jangkaan'],
    'GAB': ['lift latih', 'lift tahan', 'jangkaan'],
    'SX': ['lift latih', 'lift tahan', 'jangkaan'],
    'PORT': ['CAGR latih', 'CAGR tahan', 'MDD'],
    'CARA': ['jangkaan/sig latih', 'jangkaan/sig tahan', 'kadar isi %'],
    'P94': ['CAGR p5 jalur', 'CAGR median', 'MDD median'],
    'CARAK': ['jangkaan/sig latih', 'jangkaan/sig tahan', 'kadar isi %'],
}


def _ujian_n(A, B, G, X, PO, CA, P9, CK, ff, ii, bl):
    """Satu baris bagi SETIAP ujian dipradaftar merentas enam larian.

    Unit BERBEZA antara pradaftar (lift mata lawan CAGR % lawan jangkaan %/signal), jadi
    setiap baris membawa nama metriknya sendiri dan papan memaparkannya dalam sel. Menyusun
    merentas kumpulan pada lajur nilai membandingkan unit berlainan — papan memberi amaran
    dan menyediakan penapis kumpulan.
    """
    def gt(*pasangan):
        return ' '.join(f'{k}{"Y" if v else "N"}' for k, v in pasangan if v is not None)

    U = []
    for r in A:
        m = r.get('masuk', '')
        U.append(dict(pra='A', masuk=m, cara='C01',
                      keluar=r.get('keluar'), urutan=None, slot=None,
                      n=ii(r.get('n_tahan')), m1=ff(r.get('lift_latih')), m2=ff(r.get('lift_tahan')), m3=ff(r.get('jangkaan_tahan')),
                      menang=ff(r.get('menang'), 1), tanpa5=ff(r.get('tanpa5_tahan')),
                      p=ff(r.get('p'), 6),
                      gate=gt(('1', bl(r.get('gate1'))), ('2', bl(r.get('gate2'))),
                              ('3', bl(r.get('gate3')))),
                      lulus=bl(r.get('gate3')), ref=1 if 'semak' in m else 0,
                      nota='semak pemalsuan' if 'semak' in m else ''))
    for r in B:
        asas = r.get('masuk') == 'ASAS'
        U.append(dict(pra='B', masuk=r.get('masuk'), cara='C01', keluar=r.get('keluar'),
                      urutan=None, slot=None, n=ii(r.get('n_tahan')), m1=ff(r.get('lift_latih')), m2=ff(r.get('lift_tahan')), m3=ff(r.get('jangkaan_tahan')),
                      menang=ff(r.get('menang'), 1), tanpa5=ff(r.get('tanpa5_tahan')),
                      p=ff(r.get('p'), 6),
                      gate=gt(('0', bl(r.get('gate0'))), ('1', bl(r.get('gate1'))),
                              ('2', bl(r.get('gate2'))), ('3', bl(r.get('gate3')))),
                      lulus=bl(r.get('gate3')), ref=0,
                      nota='asas tanpa penapis masuk' if asas else r.get('peraturan', '')))
    for r in G:
        asas = r.get('konfig') == 'ASAS'
        U.append(dict(pra='GAB', k=r.get('konfig'), masuk=r.get('konfig'), cara='C01',
                      keluar='X3', urutan=None, slot=None, n=ii(r.get('n_tahan')), m1=ff(r.get('lift_latih')), m2=ff(r.get('lift_tahan')), m3=ff(r.get('jangkaan_tahan')),
                      menang=ff(r.get('menang'), 1), tanpa5=ff(r.get('tanpa5_tahan')),
                      p=ff(r.get('p'), 6),
                      gate=gt(('0', bl(r.get('gate0'))), ('1', bl(r.get('gate1'))),
                              ('2', bl(r.get('gate2'))), ('3', bl(r.get('gate3')))),
                      lulus=bl(r.get('gate3')), ref=1 if asas else 0,
                      nota='asas' if asas else ''))
    for r in X:
        asas = r.get('masuk') == 'ASAS'
        U.append(dict(pra='SX', masuk=r.get('masuk'), cara='C01', keluar=r.get('keluar'),
                      urutan=None, slot=None, n=ii(r.get('n_tahan')), m1=ff(r.get('lift_latih')), m2=ff(r.get('lift_tahan')), m3=ff(r.get('jangkaan_tahan')),
                      menang=ff(r.get('menang'), 1), tanpa5=ff(r.get('tanpa5')),
                      p=ff(r.get('p'), 6),
                      gate=gt(('0', bl(r.get('gate0'))), ('1', bl(r.get('gate1'))),
                              ('2', bl(r.get('gate2'))), ('3', bl(r.get('gate3')))),
                      lulus=bl(r.get('gate3')), ref=1 if asas else 0,
                      nota='asas' if asas else ''))
    for r in PO:
        kaw = r.get('masuk') == 'RAWAK'
        U.append(dict(pra='PORT',
                      masuk=r.get('masuk'), cara='C01', keluar=r.get('keluar'),
                      urutan=r.get('urutan'), slot=ii(r.get('slot')),
                      n=ii(r.get('n')), m1=ff(r.get('cagr_latih')), m2=ff(r.get('cagr')), m3=ff(r.get('mdd')),
                      menang=None, tanpa5=None, p=None,
                      gate=gt(('P1', bl(r.get('P1'))), ('P2', bl(r.get('P2'))),
                              ('P3', bl(r.get('P3'))), ('P4', bl(r.get('P4')))),
                      lulus=bl(r.get('lulus')),
                      nota=('kawalan tanpa isyarat · ' if kaw else '')
                           + f'nisbah {ff(r.get("nisbah"), 2)} · dedah '
                             f'{ff(r.get("dedah"), 0)}% · {ii(r.get("nb"))} benih'))
    # CARA: 6 cara x 2 tingkap dalam CSV -> SATU baris setiap cara, supaya latih dan tahan
    # duduk dalam lajur yang sama seperti setiap pradaftar lain (m1 = latih, m2 = tahan).
    lt = {r.get('cara'): r for r in CA if r.get('tingkap') == 'latih'}
    for r in CA:
        if r.get('tingkap') != 'tahan':
            continue
        c = r.get('cara')
        L = lt.get(c, {})
        h0 = ii(r.get('henti_hari0'))
        U.append(dict(pra='CARA', masuk='GB02_atau3', cara=c, keluar='X13',
                      urutan=None, slot=None, n=ii(r.get('n_isyarat')), m1=ff(L.get('jangkaan_sig')), m2=ff(r.get('jangkaan_sig')), m3=ff(r.get('kadar_isi'), 1),
                      menang=ff(r.get('menang'), 1), tanpa5=ff(r.get('tanpa5')),
                      p=ff(r.get('p'), 6),
                      gate=gt(('1', bl(r.get('CARA1'))), ('2', bl(r.get('CARA2'))),
                              ('3', bl(r.get('CARA3')))),
                      lulus=bl(r.get('CARA1')) and bl(r.get('CARA2')) and bl(r.get('CARA3')),
                      nota=f'jangkaan/isi {ff(r.get("jangkaan_isi"))}%'
                           + (f' · henti hari-0 {h0:,}' if h0 else '')))
    # P94: kohort 94 kombinasi diuji sebagai PORTFOLIO (step33/34/36). Lengan KAWALAN
    # (RAWAK/RAWAKALAM) ditanda `ref` kerana `P3` DITENTUKAN terhadap jalur mereka — baris
    # yang mendefinisikan gate tidak boleh juga menjadi ujian gate itu (P3 sendirinya
    # dipaksa False), jadi memasukkannya akan mengubah penyebut.
    for r in P9:
        kaw = str(r.get('lengan', '')).startswith('RAWAK')
        cacat = (r.get('cacat') or '').strip()
        U.append(dict(pra='P94', masuk=f"{r.get('larian')}·{r.get('lengan')}", cara='C01',
                      keluar='kohort', urutan=r.get('urutan'),
                      slot=ii(r.get('slot')) if str(r.get('slot')).isdigit() else None,
                      n=ii(r.get('n_dag')), m1=ff(r.get('cagr_p5')), m2=ff(r.get('cagr')),
                      m3=ff(r.get('mdd')), menang=None, tanpa5=None, p=None,
                      gate=gt(('P1', bl(r.get('P1'))), ('P2', bl(r.get('P2'))),
                              ('P3', bl(r.get('P3'))), ('P4', bl(r.get('P4')))),
                      lulus=bl(r.get('T1')), ref=1 if kaw else 0,
                      nota=('kawalan dipadankan (menetapkan jalur P3) · ' if kaw else '')
                           + f'alam {r.get("alam")} · nisbah {ff(r.get("nisbah"), 2)} · '
                             f'dedah {ff(r.get("dedah"), 0)}% · {ii(r.get("nb"))} benih'
                           + (f' · CACAT: {cacat}' if cacat else '')))
    # CARAK: paksi CARA pada KESEMUA enam keluar kohort (step38). `C01` ialah asas yang
    # setiap cara lain dibanding dengannya, jadi ia `ref`, bukan ujian — penyebut 30 = 5
    # cara x 6 keluar, tepat penyebut BH-FDR yang spec pradaftarkan.
    lk = {(r.get('keluar'), r.get('cara')): r for r in CK if r.get('tingkap') == 'latih'}
    for r in CK:
        if r.get('tingkap') != 'tahan':
            continue
        c, k = r.get('cara'), r.get('keluar')
        L = lk.get((k, c), {})
        h0 = ii(r.get('henti_hari0'))
        U.append(dict(pra='CARAK', masuk=f'{ii(r.get("n_masuk"))} masuk', cara=c, keluar=k,
                      urutan=None, slot=None, n=ii(r.get('n_isyarat')),
                      m1=ff(L.get('jangkaan_sig')), m2=ff(r.get('jangkaan_sig')),
                      m3=ff(r.get('kadar_isi'), 1), menang=ff(r.get('menang'), 1),
                      tanpa5=ff(r.get('tanpa5')), p=ff(r.get('p'), 6),
                      gate=gt(('1', bl(r.get('CARA1'))), ('2', bl(r.get('CARA2'))),
                              ('3', bl(r.get('CARA3')))),
                      lulus=bl(r.get('MENANG')), ref=1 if c == 'C01' else 0,
                      nota=('asas: setiap cara lain dibanding dengannya · ' if c == 'C01'
                            else '')
                           + f'jangkaan/isi {ff(r.get("jangkaan_isi"))}%'
                           + (f' · henti hari-0 {h0:,}' if h0 else '')))
    for r in U:
        if not r.get('ref'):
            r.pop('ref', None)   # baris ujian = kebanyakan; jangan bayar bait untuk ref=0
    _pangkat_n(U)
    return U


# Metrik yang menentukan pangkat dalam setiap pradaftar, sebagai indeks ke dalam METRIK_N:
# "jangkaan tahan" bagi pradaftar setiap-dagangan, "CAGR tahan" bagi portfolio. Pangkat
# dikira DALAM kumpulan sendiri sahaja — 2 mata lift dan 9% CAGR bukan unit yang sama.
PANGKAT_N = {'A': 2, 'B': 2, 'GAB': 2, 'SX': 2, 'PORT': 1, 'CARA': 1,
             'P94': 1, 'CARAK': 1}


def _pangkat_n(U):
    """Tulis `pangkat` (1 = terbaik) dalam setiap kumpulan pradaftar.

    Baris rujukan (`ref`: asas tanpa penapis, semakan pemalsuan) tidak diberi pangkat —
    ia bukan ujian dipradaftar, jadi memangkatkannya akan mengubah penyebut "3 / 280".
    """
    for pra, i in PANGKAT_N.items():
        g = [r for r in U if r['pra'] == pra and not r.get('ref')]
        kk = ('m1', 'm2', 'm3')[i]
        g.sort(key=lambda r: (r[kk] is None, -(r[kk] or 0.0)))
        for n_, r in enumerate(g, 1):
            r['pangkat'] = n_


def _skor_n(U):
    """Kad skor: kadar lulus setiap pradaftar, dikira daripada senarai ujian YANG SAMA.

    Sengaja diterbitkan daripada `U` dan bukan ditulis tangan: peratus pada kad tidak boleh
    menyimpang daripada baris yang jadual tunjukkan. Baris rujukan dibuang daripada penyebut.
    """
    NAMA = {'A': 'A · ruang MASUK', 'B': 'B · ruang KELUAR', 'GAB': 'Paksi GABUNGAN',
            'SX': 'Silang akhir', 'PORT': 'Portfolio lawan SPUS', 'CARA': 'Paksi CARA',
            'P94': 'Portfolio kohort 94', 'CARAK': 'CARA x enam keluar'}
    corong, n_uji, n_lulus = [], 0, 0
    for pra in ('A', 'B', 'GAB', 'SX', 'PORT', 'CARA', 'P94', 'CARAK'):
        g = [r for r in U if r['pra'] == pra and not r.get('ref')]
        if not g:
            continue
        tok = []
        for r in g:
            for t in (r.get('gate') or '').split():
                if t[:-1] not in tok:
                    tok.append(t[:-1])
        lulus = sum(1 for r in g if r['lulus'])
        n_uji += len(g); n_lulus += lulus
        corong.append(dict(pra=pra, nama=NAMA[pra], ujian=len(g), lulus=lulus,
                           tahap=[dict(g=k, n=sum(1 for r in g
                                                  if f'{k}Y' in (r.get('gate') or '').split()))
                                  for k in tok],
                           metrik=METRIK_N[pra][PANGKAT_N[pra]]))
    return dict(
        ujian=n_uji, lulus=n_lulus,
        peratus=round(100.0 * n_lulus / n_uji, 2) if n_uji else None,
        corong=corong,
        # "Terbaik" bermaksud terbaik SETIAP DAGANGAN. Nombor portfolio diletak bersebelahan
        # dengan sengaja: ia pradaftar yang sama, dan tanpa lajur itu kad ini akan menipu.
        terbaik=dict(
            k='GB02_atau3 × X13',
            aturan='Masuk: N19 ∪ N37 ∪ N115 (kesatuan ATAU, bukan penapis DAN). '
                   'Keluar: rsi14 > 70 → jual buka esok. Cara: C01 beli pada buka esok.',
            dagangan=8.541, menang=64.2, n=195681, tanpa5=2.858,
            slot=8, cagr=9.40, mdd=-44.82, nisbah=0.21,
            slot2=40, cagr2=13.92, mdd2=-38.38, nisbah2=0.36,
            spus_cagr=17.95, spus_mdd=-26.82, spus_nisbah=0.669,
            verdikt='Lulus KESEMUA gate setiap-dagangan (gate0–gate3) — satu daripada dua '
                    'sahaja dalam 413 ujian yang pernah melepasi gate3 pada paksi GABUNGAN. '
                    'GAGAL sebagai portfolio: 0 daripada 36 konfigurasi melepasi keempat-empat '
                    'gate portfolio, dan CAGR 9.40% berada 8.6 mata di bawah SPUS dengan MDD '
                    '18 mata lebih dalam.',
            sebab='Jurangnya diukur, bukan ditafsir: tempoh pegang 84.9 bar (≈3 pusingan slot '
                  'setahun) dan kelebihan yang hidup dalam ekor — selepas membuang 5% dagangan '
                  'terbaik yang DIAMBIL, purata jatuh kepada +1.558% setiap 4 bulan. Tiada bias '
                  'pemilihan: dagangan yang diambil memberi +8.015% lawan populasi +8.541%.',
            syarat='BERSYARAT: kolam 12 signal GB02 dan keluar X13/X15 dipilih daripada data '
                   'yang SAMA, jadi tiada tingkap bebas tinggal. Alam A02 tiada saham delist '
                   '(setiap CAGR condong ke atas).'))


# ---------------------------------------------------------------- utama
# Dokumen yang dipecah dengan bahagi_db.bahagi() kerana ia melebihi had dokumen db.
# NAMA PENUH `koleksi/doc_id`, BUKAN doc_id. Sebelum 2 Nov 2026 padanan dibuat atas
# `nama.split('/')[1]` sahaja, dan itu pepijat yang menunggu: doc_id `papan` dikongsi oleh
# `analisis/papan` DAN `kaedah_n/papan`. Memecah atas doc_id akan memecah kedua-duanya,
# sedangkan dashboard membaca `kaedah_n/papan` dengan sub() biasa — jadi tab Kombinasi N
# akan kehilangan baris secara SENYAP (KPI "Baris registry 200" sebelah teks "263 baris").
# Setiap nama di sini MESTI dibaca dengan subBhg() dalam dashboard_v2.html.
PECAH = frozenset((
    'papertrade/senarai_beli', 'papertrade/watchlist', 'prestasi/garis', 'prestasi/mfe',
    'prestasi/mae_atr', 'prestasi/harian_kaedah', 'harian/trend',
    'harian/stage', 'posisi/lorong2',
    # Daripada `main` 2 Nov 2026 (sesi lain): `posisi/jalur` (jalur jangkaan ke hadapan)
    # dan `prestasi/mae`. Nota: `mae.rows` DAHULU peta, yang bahagi() tidak boleh pecah;
    # sesi itu menukarnya kepada senarai pasangan tersusun KHUSUS supaya ia boleh dipecah,
    # jadi ia memang milik senarai ini sekarang.
    'posisi/jalur', 'prestasi/mae',
    # 2 Nov 2026: 274,573 bait pada 228 kaedah (134 Mxx + 94 kombinasi Nxx) = 12,429
    # melebihi HAD_DB. Tanpa pemecahan, jana_db.py SystemExit pada langkah 4 tolak_db.md.
    'analisis/papan',
    # 3 Nov 2026: `papertrade/moomoo` pada 93.1% had dan naik ~0.5 mata sehari - ia melanggar
    # dalam ~12 hari dan menghentikan tolakan db MALAM sepenuhnya. Halaman sudah diterbitkan
    # (#175) dengan subBhg bagi dokumen ini, jadi urutan WAJIB dipatuhi: pembaca dahulu, baru
    # pemecah. `papertrade/claude` SENGAJA TIDAK di sini walaupun ia 86.6%: `papertrade/claude_2`
    # sudah wujud sebagai dokumen BEBAS daripada pecah_claude.py, jadi bahagi() akan menulis
    # ganti serpihan posisi sebenar. PEMBETULAN 4 Nov 2026: ia tidak perlu penyelesaian lain —
    # `pecah_claude.py` sudah memecah claude.csv sendiri pada unjuran 240,000 bait (sasaran
    # 190,000), dan pengawal.yml ada remedinya. 226,050 bait hari ini masih di bawah ambang itu.
    #
    # 4 Nov 2026: `kaedah_n/papan` 234,697 bait pada 263 baris = 89.5% had, dan setiap baris
    # registry N menambah ~892 bait — jadi ia melanggar HAD_DB selepas ~30 baris lagi, dan
    # apabila itu berlaku jana_db.py SystemExit dan tolakan db MALAM berhenti sepenuhnya.
    # Halaman SUDAH membacanya dengan subBhg (dashboard_v2.html), jadi urutan wajib
    # "pembaca dahulu, baru pemecah" memang sudah dipenuhi dan baris ini selamat sekarang.
    'kaedah_n/papan',
    'papertrade/moomoo',
    # 8 Nov 2026 (v161): ringkasan setiap kaedah + lilin contoh, ~580 KB. Dibaca subBhg() sejak v161.
    'analisis/kaedah_siri',
))


def batchkan(tulis):
    """(batches, terpecah) daripada [(write, bait, kumpulan)] — lihat nota di dalam.

    Diasingkan daripada main() supaya ia boleh diuji: urutan entri dalam fail batch
    ialah protokol antara jana_db.py, tolak_db.md langkah 5 dan pengawal kelengkapan
    dalam dashboard_v2.html, dan tiada apa-apa dalam main() yang boleh mengujinya.
    """
    # Pembatchan SEDAR-BAHAGIAN. bahagi_db.py mewajibkan semua bahagian satu dokumen
    # ditolak dalam SATU batch, tetapi tolak_db.md langkah 5 membuat satu panggilan
    # ArtifactData bagi SETIAP batch_N.json — jadi bahagian yang jatuh ke fail berbeza
    # ditolak dalam panggilan berbeza, dan antara keduanya halaman melihat dokumen asas
    # yang mengisytiharkan n bahagian sementara bahagian itu belum ada. Kumpulan ialah
    # dokumen asas + semua bahagiannya; ia tidak boleh dipecahkan merentas batch.
    kump, idx = [], {}
    for w, sz, k in tulis:
        if k not in idx:
            idx[k] = len(kump); kump.append([])
        kump[idx[k]].append((w, sz))
    # Satu kumpulan disimpan utuh apabila ia MUAT dalam satu batch. Apabila ia tidak muat
    # (posisi/lorong2 ialah 3.1 MB merentas bahagian, lawan had batch 900 KB), ia dipecahkan
    # seperti dahulu dan DIREKOD dalam ringkas.json, bukan menyebabkan SystemExit: keadaan
    # itu sudah berlaku setiap malam sebelum perubahan ini dan tiada apa yang rosak. Yang
    # membuatnya selamat ialah pengawal kelengkapan dalam subBhg (dashboard_v2.html):
    # halaman tidak merender sehingga setiap bahagian dengan `induk` sepadan tiba, jadi
    # tingkap antara dua panggilan tolakan memapar "Memuatkan…", bukan jadual separa.
    batches, cur, size, terpecah = [], [], 0, []
    for g in kump:
        gs = sum(sz for _, sz in g)
        if gs > HAD_BATCH and len(g) > 1:
            terpecah.append(f'{g[0][0]["collection"]}/{g[0][0]["doc_id"]} ({len(g)} bahagian, {gs} bait)')
            # Dokumen ASAS ditolak TERAKHIR apabila kumpulannya tidak muat satu batch.
            # Asas membawa `bahagian.id` (induk) yang halaman bandingkan dengan setiap
            # bahagian sebelum merender. Dengan asas terakhir, halaman yang sudah terbuka
            # terus merender set LAMA yang lengkap sepanjang tingkap tolakan, dan bertukar
            # kepada set baharu dalam satu detik apabila asas tiba. Dengan asas DAHULU
            # (tingkah laku sebelum 3 Nov 2026) asas mengisytiharkan induk baharu selama
            # beberapa minit sementara bahagian masih lama, jadi tiada apa yang padan dan
            # tab Posisi memapar "Belum ada posisi dalam pangkalan data" - 1,641 posisi Nxx
            # dilaporkan kosong pada 3 Nov 2026. Urutan dalam fail batch MESTI dikekalkan.
            g = g[1:] + [g[0]]
        if cur and (size + gs > HAD_BATCH or len(cur) + len(g) > 50):
            batches.append(cur); cur, size = [], 0
        for w, sz in g:
            if cur and (size + sz > HAD_BATCH or len(cur) >= 50):
                batches.append(cur); cur, size = [], 0
            cur.append(w); size += sz
    if cur:
        batches.append(cur)
    return batches, terpecah


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--keluar', required=True); ap.add_argument('--folder', default=PT); ap.add_argument('--stor', default=STOR)
    ap.add_argument('--versi', help='JSON {"koleksi/doc": versi} bagi if_version'); ap.add_argument('--masa')
    ap.add_argument('--awal', action='store_true', help='paparan awal (paparan_awal.py): harga tutup belum muktamad, '
                    'folder salinan; label harian/status dan tiada tembakan pengawas')
    a = ap.parse_args(argv)
    masa = (pd.Timestamp(a.masa).tz_localize('Asia/Kuala_Lumpur') if a.masa else pd.Timestamp.now(tz='Asia/Kuala_Lumpur'))
    dibina = masa.strftime('%Y-%m-%d %H:%M') + ' MYT'
    st = json.load(open(os.path.join(a.folder, 'status_harian.json'), encoding='utf-8')) if os.path.exists(os.path.join(a.folder, 'status_harian.json')) else {}
    malam = st.get('malam', {}); beli = st.get('beli', {}); S = malam.get('sesi', '') or sesi_stor()
    harga_pada = f"{S} tutup (bar harian yfinance muktamad; GitHub Actions)" if S else ''
    nota_pos = (f"Dikemas kini oleh GitHub Actions (standard/harian_c.py) {malam.get('masa', '')}: harga tutup {S}; keluar dinilai dengan "
                'enjin rasmi; harga beli sementara dibetulkan kepada buka rasmi bar harian; baris keluar dibekukan; "menunggu" = '
                'isyarat keluar pada tutup terakhir, harga keluar = buka sesi seterusnya.')
    if a.awal:   # paparan_awal.py (13 Nov 2026): salinan, tiada apa dikomit; harian.yml menggantinya dengan data muktamad
        harga_pada = f"{S} tutup (PAPARAN AWAL: tarikan yfinance sejurus selepas tutup, belum muktamad)"
        nota_pos = (f"PAPARAN AWAL {dibina}: harga tutup {S} daripada tarikan yfinance sejurus selepas tutup (belum muktamad); "
                    'posisi dinilai dengan enjin rasmi dalam salinan dan TIDAK dikomit. Keputusan rasmi = harian.yml selepas data '
                    'muktamad (>= 00:20 UTC); senarai beli/watchlist masih sesi sebelumnya. ' + nota_pos)
    docs = {}
    M = baca_csv(os.path.join(a.folder, 'moomoo.csv'))
    docs['papertrade/moomoo'] = dict(akaun='4135388', dibina=dibina, harga_pada=harga_pada, nota=nota_pos, rows=[baris_db(r) for r in M])
    # dokumen lama (halaman v90+ membaca papertrade/ringkas_m; ini sandaran sahaja): gugurkan medan teks panjang jika melebihi
    # had satu dokumen (23 Okt 2026: medan audit yang diisi menjadikannya 270 KB)
    gugur = []
    for k in ('gred_pada', 'pemangkin_url', 'kewangan_ringkas', 'rs_tanda', 'pemangkin', 'sumber_earnings', 'nota'):
        if bait(docs['papertrade/moomoo']) < HAD_DB - 2000:
            break
        for x in docs['papertrade/moomoo']['rows']:
            x.pop(k, None)
        gugur.append(k)
    if gugur:
        docs['papertrade/moomoo']['medan_digugurkan'] = gugur
    C = []
    fail_c = sorted(glob.glob(os.path.join(a.folder, 'claude*.csv')), key=nombor_fail)
    for p in fail_c:
        R = baca_csv(p); C += R
        n = nombor_fail(p)
        docs[f"papertrade/{'claude' if n == 1 else f'claude_{n}'}"] = dict(dibina=dibina, harga_pada=harga_pada, nota=nota_pos,
                                                                         rows=[baris_db(r) for r in R])
    # slot (panel Papertrade C) dan isyarat dibatalkan pada belian terakhir
    import importlib
    slot = {}
    for r in C:
        if not sah(r):
            continue
        x = slot.setdefault(r['kaedah'], dict(claude_jumlah=0, claude_terbuka=0, moomoo=0, moomoo_termasuk_warisan=0))
        x['claude_jumlah'] += 1
        x['claude_terbuka'] += not SH.benar(r.get('tutup_semua') if r.get('tutup_semua') else r.get('keluar'))
    for r in M:
        x = slot.setdefault(r['kaedah'], dict(claude_jumlah=0, claude_terbuka=0, moomoo=0, moomoo_termasuk_warisan=0))
        x['moomoo_termasuk_warisan'] += 1
        x['moomoo'] += r.get('sumber') == 'harian' and not SH.benar(r.get('keluar'))
    for k, x in slot.items():
        try:
            x['nama'] = importlib.import_module(f'kaedah.{k}').NAMA
        except Exception:
            x['nama'] = ''
    batal = [l.split(': ', 1)[0].split(' ')[::-1] + [l.split(': ', 1)[1]] for l in beli.get('langkau', []) if ': ' in l]
    if 'papertrade/claude' in docs:
        docs['papertrade/claude'].update(slot=dict(sorted(slot.items(), key=lambda kv: int(kv[0][1:]) if kv[0][1:].isdigit() else 9999)),
                                         batal=batal, nota_slot='claude_terbuka = posisi Papertrade C yang belum tutup kedua-dua lorong; '
                                         'moomoo = posisi Moomoo warisan (sumber harian) yang belum keluar.')
    # senarai beli (dipulihkan 6 Nov 2026, audit dashboard v154 pepijat #7): isyarat pada tutup `tarikh_isyarat`,
    # dibeli maya pada buka sesi berikutnya oleh beli.yml. Bentuk lajur padat (lajur + rows) kerana 1,000+ baris;
    # hanya medan yang pemilik perlukan sebelum pasaran buka (henti, buka_maks, sasaran). Dipecah jika perlu (PECAH).
    sb = baca_csv(os.path.join(a.folder, 'senarai_beli.csv'))
    lihat = {r['saham'] for r in sb}
    LAJUR_SB = ('saham', 'kaedah', 'harga_rujukan', 'buka_maks', 'henti', 'sasaran', 'belian_ke', 'asal',
                'pct_dipenuhi', 'gred_keseluruhan')
    NOMBOR_SB = {'harga_rujukan', 'buka_maks', 'henti', 'sasaran', 'pct_dipenuhi'}
    def _sb(r, k):
        v = (r.get(k) or '').strip()
        if not v:
            return None
        if k in NOMBOR_SB:
            try:
                return round(float(v), 4)
            except ValueError:
                return None
        if k == 'belian_ke':
            return int(float(v)) if v.replace('.', '', 1).isdigit() else None
        return v
    docs['papertrade/senarai_beli'] = dict(
        tarikh_isyarat=sb[0].get('tarikh_isyarat', '') if sb else '', tarikh_imbasan=sb[0].get('tarikh_imbasan', '') if sb else '',
        dibina=dibina, lajur=list(LAJUR_SB), rows=[[_sb(r, k) for k in LAJUR_SB] for r in sb],
        definisi='Isyarat lengkap pada tutup tarikh_isyarat; beli maya pada buka sesi berikutnya (beli.yml), dibatalkan jika '
                 'buka <= henti atau buka > buka_maks. Bukan cadangan wang sebenar: hanya kaedah berstatus TERBUKTI dalam '
                 'analisis/kad_skor bermakna untuk itu.')
    # watchlist (dibahagi bawah had saiz)
    import kalendar_earnings as KE
    KAL = KE.muat()   # tarikh earnings sebenar (earn_sebenar) bagi ringkas_c/m dan watchlist
    wl = baca_csv(os.path.join(a.folder, 'watchlist.csv'))
    docs['papertrade/watchlist'] = dict(
        definisi='Hampir Signal: semua syarat entry selain pencetus dipenuhi; pencetus dalam <=2% (pct_dipenuhi = 100 - jarak_pct, '
                 'maks 99.9). Maks 5 setiap kaedah. Terkeluar signal dibuang serta-merta (tugasan_v3 §3).',
        dibina=malam.get('masa', dibina), gred_pada=st.get('gred', {}).get('tarikh', ''), pemangkin_pada=st.get('gred', {}).get('tarikh', ''),
        tarikh_data=wl[0]['tarikh_data'] if wl else S, rows=[earn_sebenar(baris_db(r, PETA_WATCH), r, KAL) for r in wl])
    # prestasi
    mae = penurunan_maks(M, C, a.stor)
    # 2 Nov 2026: rows ditukar daripada peta kepada senarai pasangan tersusun supaya dokumen
    # boleh DIBAHAGI (ia melebihi had 262,144 bait). Bentuk sama seperti prestasi/mae_atr.
    docs['prestasi/mae'] = dict(rows=sorted([k, v] for k, v in mae.items()), dibina=dibina,
                                harga_hingga=f'{S} tutup',
                                definisi='Penurunan maksimum % = (harga rendah terendah sejak hari beli hingga hari ini, atau sehingga keluar) ÷ harga beli − 1, maksimum 0. Bagi posisi keluar: rendah hari sebelum hari keluar dan harga keluar. Kunci: akaun|saham|kaedah|tarikh_beli (akaun M=Moomoo, C=Claude). ATR isyarat: prestasi/mae_atr.')
    # 23 Okt 2026: atr dipindah ke dokumen sendiri (dibahagi) kerana mae + atr melebihi had satu dokumen
    docs['prestasi/mae_atr'] = dict(rows=sorted([k, v] for k, v in atr_isyarat(M, C, a.stor).items()), dibina=dibina,
                                    harga_hingga=f'{S} tutup', definisi='ATR14 % pada hari isyarat (bar terakhir sebelum hari beli). '
                                    'rows: [akaun|saham|kaedah|tarikh_beli, %].')
    # `prestasi/ringkasan` DIHENTIKAN 6 Nov 2026 (audit dashboard v154 pepijat #5): ~91 KB ditolak setiap
    # hari tetapi tiada pembaca dalam dashboard_v2.html, dan ia masih menulis label TERUSKAN/PERHATI/
    # HENTIKAN yang halaman buang 29 Okt. Satu jawapan "kaedah mana" kini `analisis/kad_skor`.
    # Fungsi prestasi() dikekalkan (dipanggil oleh ujian/alat lain jika ada); dokumen db lama kekal
    # dalam db sehingga dipadam, tanpa pembaca.
    # papertrade/ringkas_c, ringkas_m: semua baris dalam bentuk padat (halaman v90 membaca ini sahaja, bukan claude*)
    # SATU kumpulan keatoman bagi setiap panggilan ringkas_pt (bukan dict rata). `ringkas_c`
    # ialah 22 dokumen / 3.3 MB: sebagai dokumen BEBAS ia bertaburan merentas fail batch dengan
    # dokumen asasnya di mana-mana, dan halaman tidak boleh berhimpun sehingga setiap bahagian
    # DAN asas dengan induk sepadan tiba. Pada 3 Nov 2026 itu memapar "Belum ada posisi dalam
    # pangkalan data" bagi 1,641 posisi Nxx. Sebagai kumpulan, batchkan() meletakkan asasnya
    # TERAKHIR, jadi halaman kekal memapar set lama yang lengkap sepanjang tolakan.
    pra = []
    dc = docs.get('papertrade/claude', {})
    for kod, R, meta in (('c', [earn_sebenar(baris_db(r), r, KAL) for r in C], {k: dc[k] for k in ('dibina', 'harga_pada', 'nota', 'slot', 'batal') if k in dc}),
                         ('m', [earn_sebenar(baris_db(r), r, KAL) for r in M], {k: v for k, v in docs['papertrade/moomoo'].items() if k not in ('rows', 'medan_digugurkan')})):
        pra.append(('papertrade', list(ringkas_pt(R, f'ringkas_{kod}', meta))))
    # papertrade/ringkas_f (v195, 11 Dis 2026): Papertrade F (Top 100 "Setiap minggu") dalam bentuk baris yang sama dengan C,
    # daripada jejak_f3/posisi.csv (standard/posisi_f3.py, jejak_f.yml). Tiada fail -> tiada dokumen (halaman: menunggu).
    pf = os.path.join(BS2, 'jejak_f3', 'posisi.csv')
    if os.path.exists(pf):
        RF = [earn_sebenar(baris_db(r), r, KAL) for r in baca_csv(pf)]
        hh = baca_csv(os.path.join(BS2, 'jejak_f3', 'hari.csv'))   # sesi terakhir yang diproses = harga tutup terkini lejar
        hf = max((r.get('tarikh') or '' for r in hh), default='')
        hf = f'{hf[:4]}-{hf[4:6]}-{hf[6:8]}' if len(hf) == 8 else hf
        pra.append(('papertrade', list(ringkas_pt(RF, 'ringkas_f', dict(
            dibina=dibina, harga_pada=f'{hf} tutup' if hf else '',
            nota='Papertrade F: Top 100 setup "Setiap minggu" (CS23), maya, 1 unit; beli harga buka sesi selepas isyarat; '
                 'lorong 1 = cara B (stop 4×ATR14, pegang >= 20 sesi, jual selepas tutup bawah purata 20 hari); '
                 'lorong 2 = pegang lebih lama. Sumber jejak_f3/lejar.csv (cs_hadapan25.py).')))))
    garis, mfe = garis_harga(M, C, a.stor)
    docs['prestasi/garis'] = dict(garis, dibina=dibina, harga_hingga=f'{S} tutup',
                                  definisi='rows: {s: saham, c: tutup sejajar dengan tarikh (null = tiada bar)} bagi saham yang masih ada '
                                           'posisi terbuka; spy: [tarikh, buka, tutup] sejak belian terawal.')
    docs['prestasi/mfe'] = dict(rows=mfe, dibina=dibina, harga_hingga=f'{S} tutup',
                                definisi='Kenaikan maksimum % (MFE) = (harga tinggi tertinggi sejak hari beli hingga hari ini, atau sehingga '
                                         'sehari sebelum keluar lorong kaedah, dan harga keluar) ÷ harga beli − 1, minimum 0. '
                                         'rows: [akaun|saham|kaedah|tarikh_beli, %].')
    docs['prestasi/harian_kaedah'] = dict(harian_kaedah(M, C, a.stor, TERKINI if a.stor == STOR else None), dibina=dibina, harga_hingga=f'{S} tutup',
                                          definisi='rows: {a: akaun M|C|G, k: kaedah, np: jumlah posisi, j: untung purata %, d: untung '
                                                   'harian % sejajar tarikh (null = tiada posisi), n: posisi dipegang, ev: [[indeks hari, beli, keluar untung, '
                                                   'keluar rugi]]}; k Semua = semua kaedah; spy: untung harian % SPY. Untung harian = '
                                                   'Σ perubahan nilai ÷ Σ nilai awal hari (posisi USD sama; keluar ikut lorong kaedah).')
    # v158 (reka bentuk v5.1, 7 Nov 2026): prestasi/untung_siri = untung purata SEMUA posisi C lawan SPUS tempoh sama
    # setiap sesi (yang dijual pada harga jualan; posisi terbuka sahaja berat sebelah ke atas - siri_v158.py);
    # analisis/t4_siri = pulangan lorong T4 L1 setiap kaedah + jalur rawak + SPUS (carta Pilih kaedah).
    try:
        import siri_v158 as SV
        sp = spus_siri()
        mula = min((int(r['tarikh_beli'].replace('-', '')) for r in C if r.get('tarikh_beli')), default=0)
        docs['prestasi/untung_siri'] = dict(SV.untung_semua(C, SV.harga_tutup(a.stor, TERKINI if a.stor == STOR else None, mula), sp),
                                            dibina=dibina, harga_hingga=f'{S} tutup',
                                            definisi='t: sesi; u: untung purata % SEMUA posisi Papertrade C yang dibeli hingga sesi itu '
                                                     '(dijual = harga jualan, terbuka = tutup sesi); s: purata SPUS tempoh sama %; n: posisi.')
        t4 = SV.t4_siri(sp, had_bait=int(HAD_DB * 0.7), bait=bait)
        if t4:
            docs['analisis/t4_siri'] = dict(t4, dibina=dibina,
                                            definisi='k: pulangan % lorong T4 L1 (10 slot) setiap kaedah sejak mula; p50/p95: jalur 20 cabutan rawak; '
                                                     'spus: buka sesi pertama hingga tutup; pil: [id, lebih SPUS mata] menurun.')
    except Exception as e:  # noqa: BLE001
        print(f'amaran: prestasi/untung_siri / analisis/t4_siri gagal: {e!r}', file=sys.stderr)
    # harian/trend (pill Trend D10+H2, ATR14% + kuintil, rejim SPY), harian/stage (lajur Stage Analysis mingguan) dan
    # posisi/lorong2 (candlestick + paras lorong 2 setiap saham|tarikh_beli); kegagalan di sini tidak menghalang dokumen lain
    try:
        import trend_status as TS, lorong2_siri as L2, stage as ST
        tk = TERKINI if a.stor == STOR else None
        H, nota_h = TS.muat_harga(a.stor, tk, lajur=('date', 'open', 'high', 'low', 'close', 'volume'))
        I, _ = TS.muat_harga(a.stor, tk, fail=('harga_idx.csv',))
        lama = json.load(open(TS.FAIL, encoding='utf-8')) if a.stor == STOR and os.path.exists(TS.FAIL) else None
        docs['harian/trend'] = dict(TS.bawa_semalam(TS.dokumen(H, TS.alam(a.folder, H), nota_h, I), lama), dibina=dibina)
        docs['posisi/lorong2'] = dict(L2.dokumen(H, a.folder), dibina=dibina, harga_hingga=f'{S} tutup')
        docs['harian/stage'] = dict(ST.dokumen(H, TS.alam(a.folder, H), I), dibina=dibina)
        # saham papertrade F di luar stor Shariah (standard/papar_f3.py, dijana jejak_f.yml): tambah baris yang belum ada
        try:
            import papar_f3 as PF
            for k, p in (('harian/trend', PF.TREND), ('harian/stage', PF.STAGE)):
                if os.path.exists(p):
                    d, n = PF.gabung(dict(docs[k]), json.load(open(p, encoding='utf-8')))
                    if bait(d) <= 0.95 * HAD_DB:
                        docs[k] = d
                    else:
                        print(f'amaran: {k} + F melebihi had db; baris F tidak ditambah', file=sys.stderr)
        except Exception as e3:  # noqa: BLE001
            print(f'amaran: gabung trend/stage F gagal: {e3!r}', file=sys.stderr)
        try:  # posisi/jalur: jalur jangkaan ke hadapan (carta kedua helaian posisi)
            import jalur_jangka as JJ
            docs['posisi/jalur'] = dict(JJ.dokumen(H, docs['posisi/lorong2'].get('rows')),
                                        dibina=dibina, harga_hingga=f'{S} tutup')
        except Exception as e2:  # noqa: BLE001
            print(f'amaran: posisi/jalur gagal: {e2!r}', file=sys.stderr)
    except Exception as e:  # noqa: BLE001
        print(f'amaran: harian/trend / harian/stage / posisi/lorong2 gagal: {e!r}', file=sys.stderr)
    ps = portfolio_slot(dibina)
    if ps:
        docs['prestasi/portfolio_slot'] = ps
    # papertrade/f3: papertrade Top 100 "Setiap minggu" (kajian/carian_setup/cs_hadapan25.py, jejak_f.yml; keputusan pengguna
    # 5 Dis 2026: laporan dan semakan sama seperti M/N). Dokumen dijana penjejak; di sini hanya dibaca dan dicap masa.
    pf3 = papertrade_f3(dibina)
    if pf3:
        docs['papertrade/f3'] = pf3
    # analisis/papan: Papan Penganalisis (standard/penganalisis.py, Actions analisis.yml selepas Lejar Penuh) untuk tab Analisis
    pa = os.path.join(BS2, 'data', 'analisis', 'papan.json')
    if os.path.exists(pa):
        docs['analisis/papan'] = json.load(open(pa, encoding='utf-8'))
    # analisis/lift: lift setiap kaedah atas kolam Lejar (standard/lift_kaedah.py, analisis.yml).
    # Dokumen BERASINGAN daripada `analisis/papan` dengan sengaja: papan memberi SKOR (backtest +
    # hadapan) dan hanya boleh memangkat Mxx kerana Nxx tiada backtest set 431; dokumen ini tidak
    # memakai backtest sama sekali, jadi ia memangkat kesemua Mxx + Nxx atas data hadapan sahaja.
    # 64,569 bait pada 180 baris (6 Nov 2026) = 24.6% HAD_DB; ~300 bait setiap baris, jadi ia jauh
    # daripada memerlukan PECAH. Jangan tambah ke PECAH sebelum halaman membacanya dengan subBhg().
    pl = os.path.join(BS2, 'data', 'analisis', 'lift.json')
    if os.path.exists(pl):
        docs['analisis/lift'] = json.load(open(pl, encoding='utf-8'))
    # analisis/kad_skor: kad skor keputusan (standard/kad_skor.py, analisis.yml; pradaftar
    # standard/SPEC_KAD_SKOR.md, 6 Nov 2026) = SATU jawapan "kaedah mana" bagi tab Pilih kaedah.
    # Bentuk lajur (`kol` + baris senarai): 104,664 bait pada 222 kaedah (6 Nov 2026) = 40% HAD_DB,
    # ~470 bait setiap baris; jangan tambah ke PECAH sebelum halaman membacanya dengan subBhg().
    pk = os.path.join(BS2, 'data', 'analisis', 'kad_skor.json')
    if os.path.exists(pk):
        docs['analisis/kad_skor'] = json.load(open(pk, encoding='utf-8'))
    # analisis/skor_kaedah: Skor Kaedah 0-100 (standard/skor_kaedah.py, analisis.yml selepas kad_skor.py;
    # pradaftar 9 Nov 2026 standard/SPEC_SKOR_KAEDAH.md) = pangkat MAKLUMAT, bukan keputusan; dibaca v167
    # (panel Pilih kaedah + jubin helaian kaedah). Bentuk lajur (kol + baris): ~87 KB pada 223 kaedah = 33% HAD_DB.
    psk = os.path.join(BS2, 'data', 'analisis', 'skor_kaedah.json')
    if os.path.exists(psk):
        docs['analisis/skor_kaedah'] = json.load(open(psk, encoding='utf-8'))
    # analisis/kaedah_siri: ringkasan setiap kaedah untuk helaian kaedah v161 (standard/kaedah_siri.py,
    # analisis.yml; 8 Nov 2026): sebab keluar, taburan, 3 contoh dagangan dengan lilin. ~580 KB pada
    # 223 kaedah, jadi ia DIPECAH (PECAH) dan halaman membacanya dengan subBhg() atas permintaan
    # (S.muatRujukan, hanya bila helaian kaedah dibuka).
    pks = os.path.join(BS2, 'data', 'analisis', 'kaedah_siri.json')
    if os.path.exists(pks):
        docs['analisis/kaedah_siri'] = json.load(open(pks, encoding='utf-8'))
    # institusi/kumpulan: aliran institusi 13F setiap sektor/industri (standard/institusi_13f.py, institusi.yml
    # mingguan; 6 Nov 2026). Paparan sahaja dalam tab Sektor. ~170 baris, jauh di bawah HAD_DB.
    pi = os.path.join(BS2, 'data', 'institusi', 'db.json')
    if os.path.exists(pi):
        docs['institusi/kumpulan'] = json.load(open(pi, encoding='utf-8'))
    # kumpulan/peta: pangkat kekuatan sektor/industri + perubahan pangkat 5/21 sesi (standard/peta_kumpulan.py daripada
    # data/kumpulan/gred_kumpulan*.csv, gred_kumpulan.yml harian; 12 Nov 2026). Paparan sahaja dalam Rujukan → Sektor
    # (panel "Peta industri"). ~35–45 KB pada 149 kumpulan, jauh di bawah HAD_DB.
    import peta_kumpulan
    pk = peta_kumpulan.bina()
    if pk:
        docs['kumpulan/peta'] = pk
    # sektor/snapshot (dijana mingguan; medan posisi dikemas kini jika fail ada)
    snap = os.path.join(BS2, 'data', 'db', 'sektor_snapshot.json')
    if os.path.exists(snap):
        docs['sektor/snapshot'] = json.load(open(snap, encoding='utf-8'))
    # harian/status: kesegaran data (halaman: kemaskini_pagi, harga_tutup_pada, tarikh_data_pagi; header "Kemas kini terakhir")
    rk = malam
    docs['harian/status'] = dict(
        dikemaskini=dibina, harga_tutup_pada=S, tarikh_data_pagi=S, paparan_awal=bool(a.awal),
        sumber=('PAPARAN AWAL (standard/paparan_awal.py): harga tutup belum muktamad, tidak dikomit; rasmi selepas harian.yml'
                if a.awal else 'GitHub Actions (standard/harian_c.py) + sesi Claude tolak db'),
        kemaskini_pagi=rk.get('masa', ''), tarikh_data=S, scan_malam=rk.get('masa', ''),
        kemaskini_pagi_ringkas=dict(C_keluar_baru=(rk.get('keluar_baru_jumlah') or {}).get('C', 0),
                                    M_keluar_baru=(rk.get('keluar_baru_jumlah') or {}).get('M', 0), menunggu_buka=rk.get('menunggu', 0),
                                    tidak_dibeli_baru=len(rk.get('tidak_dibeli') or []), watchlist_dibuang=rk.get('watchlist_dibuang', 0)),
        senarai_beli=dict(claude=len(sb), jumlah=len(sb), moomoo=0, saham_unik=len(lihat), watchlist=len(wl)),
        beli_dirancang=len(sb), beli_pada=beli.get('masa', ''), beli_ringkas=dict(direkod=beli.get('direkod', 0), dilangkau=beli.get('dilangkau', 0)),
        gred_pada=st.get('gred', {}).get('masa', ''), ralat=(rk.get('ralat_kaedah') or [])[:20],
        # v172 (9 Nov 2026, keputusan pengguna; maklumat sahaja): ticker yang datanya dikuarantin (kad Saluran) dan
        # keputusan terbuka KOORDINATOR (baris di bawah jalur keputusan Hari ini; BUKAN keputusan kad skor).
        kuarantin=kuarantin_aktif(), keputusan_terbuka=keputusan_terbuka_db())
    kn = kaedah_n(dibina)
    if kn:
        docs['kaedah_n/papan'] = kn
    # SANDARAN TIDAK DITOLAK LAGI (6 Nov 2026; audit v154 pepijat #6). `papertrade/claude`, `claude_2…N` (1:1
    # dengan claude*.csv) dan `papertrade/moomoo(+_2)` ialah ~62% bait tolakan harian, tetapi halaman hanya
    # membacanya jika `ringkas_c`/`ringkas_m` TIADA (subRingkas -> lama()). Dengan daftar versi (lihat
    # versi_selepas.json di bawah) setiap dokumen yang ditolak mesti diketahui versinya; menolak 170 dokumen yang
    # tidak dibaca hanya menambah 30 batch dan 170 versi untuk dijejak. JANA_SANDARAN=1 memulihkannya.
    if os.environ.get('JANA_SANDARAN') != '1':
        for k in [k for k in docs if re.fullmatch(r'papertrade/(claude(_\d+)?|moomoo(_\d+)?)', k)]:
            docs.pop(k)
    # tulis + bahagi + batch
    os.makedirs(a.keluar, exist_ok=True)
    # --versi menerima peta rata {"koleksi/doc": versi} ATAU daftar db `meta/versi_db` ({"versi": {...}}).
    versi = json.load(open(a.versi)) if a.versi else {}
    # robot/kerja (tab Robot, 16 Nov 2026; standard/robot_kerja.py; paparan sahaja). Larian tugasan Claude tiada
    # API dalam sesi berjadual, jadi masa larian sesi INI direkod dalam medan `robot_claude` daftar versi: medan itu
    # dibaca di sini daripada --versi dan ditulis semula ke versi_selepas.json (tolak_db.md langkah 3 -> 5c
    # menyalin keseluruhan `data`, jadi ia terbawa tanpa perubahan prosedur). Gagal = amaran, bukan henti.
    robot_claude = versi.get('robot_claude') if isinstance(versi.get('robot_claude'), dict) else {}
    try:
        import robot_kerja
        mu = masa.tz_convert('UTC').to_pydatetime()
        robot_claude = robot_kerja.kemas_robot_claude(robot_claude, mu, awal=a.awal)
        docs['robot/kerja'] = robot_kerja.bina(masa=mu, robot_claude=robot_claude)
    except Exception as e:
        print(f'  AMARAN robot/kerja tidak dibina: {e}', file=sys.stderr)
    if isinstance(versi.get('versi'), dict):
        versi = versi['versi']
    tulis = []
    semua = [(nama.split('/')[0], bahagi(d, nama.split('/')[1], 200000) if nama in PECAH
              else [(nama.split('/')[1], d)]) for nama, d in docs.items()]
    semua += pra   # sudah dibahagi oleh ringkas_pt; setiap panggilan = satu kumpulan keatoman
    hampir = []                 # dokumen >= 85% had, dilapor dalam ringkas.json
    for kol, bahagian in semua:
        # `kump_id` = kumpulan keatoman: satu bagi setiap operasi bahagi(), supaya SEMUA
        # bahagiannya ditolak dalam satu panggilan. Ia datang daripada operasi pecahan itu
        # sendiri, BUKAN daripada bentuk nama: `papertrade/claude_7` nampak seperti bahagian
        # tetapi ialah dokumen BEBAS daripada pecah_claude.py, dan mengumpulkannya dengan
        # `claude` memaksa 13.6 MB ke satu batch (diuji; ia gagal).
        kump_id = f'{kol}/{bahagian[0][0]}' if len(bahagian) > 1 else None
        for doc_id, dd in bahagian:
            sz = bait(dd)
            if sz >= HAD_DB:
                raise SystemExit(f'{kol}/{doc_id}: {sz} bait melebihi had db {HAD_DB} (jalankan pecah_claude.py --pecah)')
            # AMARAN sebelum ia menjadi SystemExit. `analisis/papan` dan `kaedah_n/papan`
            # kedua-duanya tumbuh melepasi had sambil kelihatan baik-baik sahaja pada larian
            # sebelumnya, dan apabila had itu dilanggar ia menghentikan tolakan db MALAM,
            # bukan sesi kerja. 85% memberi ruang satu kohort lagi untuk dilihat dahulu.
            if sz >= 0.85 * HAD_DB and f'{kol}/{doc_id}' not in PECAH:
                hampir.append((f'{kol}/{doc_id}', sz))
                print(f'  AMARAN {kol}/{doc_id}: {sz} bait = '
                      f'{100.0 * sz / HAD_DB:.1f}% had db — tukar halaman kepada subBhg() '
                      f'dan tambah ke PECAH sebelum ia melebihi {HAD_DB}', file=sys.stderr)
            p = os.path.join(a.keluar, kol, doc_id + '.json'); os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, 'w', encoding='utf-8').write(padat(dd))
            w = dict(op='set', collection=kol, doc_id=doc_id, file_path=os.path.abspath(p))
            v = versi.get(f'{kol}/{doc_id}')
            if v:
                w['if_version'] = int(v)
            tulis.append((w, sz, kump_id or f'{kol}/{doc_id}'))
    batches, terpecah = batchkan(tulis)
    fail = []
    for i, bt in enumerate(batches):
        p = os.path.join(a.keluar, f'batch_{i}.json'); json.dump(bt, open(p, 'w'), indent=1); fail.append(p)
    ring = dict(dibina=dibina, sesi=S, dokumen=len(tulis), batch=fail, kumpulan_terpecah=terpecah, hampir_had=hampir, tanpa_versi=[f"{w['collection']}/{w['doc_id']}" for w, _, _ in tulis if 'if_version' not in w],
                pengawas=dict(tembak=[], nota='paparan awal: tiada tembakan') if a.awal else pengawas(st, masa))
    json.dump(ring, open(os.path.join(a.keluar, 'ringkas.json'), 'w'), ensure_ascii=False, indent=1)
    # DAFTAR VERSI (6 Nov 2026). ArtifactData kini enggan menyimpan dokumen db ke fail (`out_dir`)
    # kerana dokumen itu "mungkin ditulis orang lain", jadi sesi berjadual tidak lagi boleh MEMBACA
    # versi ~250 dokumen tanpa memuatkan 36 MB ke dalam perbualan - tolakan db gagal 4-6 Nov 2026.
    # Penyelesaian: versi DIKIRA. Setiap tulisan menaikkan versi tepat 1 (diukur: 1->2, 12->13), dan
    # hanya paip ini menulis dokumen ini (peraturan db: tulis = admin). Jadi selepas semua batch
    # berjaya, versi baharu = pin + 1 (dokumen baharu = 1). Fail ini ditolak sebagai `meta/versi_db`
    # (dokumen kecil, dibaca dengan `get` tanpa out_dir) dan menjadi --versi larian berikutnya.
    baru = dict(versi)
    for w, _, _ in tulis:
        baru[f"{w['collection']}/{w['doc_id']}"] = int(w['if_version']) + 1 if 'if_version' in w else 1
    json.dump(dict(versi=dict(sorted(baru.items())), dibina=dibina, sesi=S, robot_claude=robot_claude,
                   nota='Daftar versi dokumen db yang ditulis jana_db.py (tolak_db.md langkah 3/5c). '
                        'Sah HANYA jika setiap batch larian itu berjaya. robot_claude = larian terakhir tugasan '
                        'berjadual Claude untuk tab Robot (robot_kerja.py).'),
              open(os.path.join(a.keluar, 'versi_selepas.json'), 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(ring, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
