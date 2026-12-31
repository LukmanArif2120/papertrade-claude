# Kad skor keputusan (satu jawapan)

Dijana 2026-12-31 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-23 dan ≥ 10 hari beli dalam setiap rejim (kini ON 4, OFF 48; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-13

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-12-30 (1 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **98,196 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 230 kaedah, 52 hari beli (rejim ON 4, OFF 48); 36,141 posisi isian bina semula dan 194 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-30.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 110 |
| BELUM CUKUP | 120 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 134 hari beli langsung (ada 52) **dan** ≥ 10 dalam rejim ON (ada 4) **dan** ≥ 10 dalam rejim OFF (ada 48). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-23 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 52); ~2027-04-13. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur  | BELUM CUKUP | 37 / 30 | 21 (0/21) | -1.60 | -1.73 | -0.187 [-0.651, +0.276] | +3.32 | 46 | 0.77 | -3.00 | 0 | 51 | +1.47 vs -5.10 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 114 / 82 | 35 (2/33) | +0.11 | -0.37 | +0.109 [-0.192, +0.409] | +2.85 | 29 | 2.53 | -1.69 | 6 | 52 | +9.03 vs -5.55 |
| `N203X36` Gap 2% lalu MA20 silang MA50 | GAGAL | 68 / 10 | 23 (3/20) | +1.34 | +1.34 | +0.180 [-0.437, +0.798] | +2.82 | 47 | 1.80 | -0.44 | 0 | 32 | +2.36 vs -4.57 |
| `N53X36` Supertrend + ADX>25 → keluar | GAGAL | 231 / 150 | 37 (3/34) | -0.62 | -0.62 | +0.031 [-0.283, +0.345] | +2.80 | 35 | 1.60 | -2.89 | 0 | 39 | -5.81 vs -4.71 |
| `N201X36` MA20 silang MA50 atas MA50 x | GAGAL | 154 / 31 | 30 (3/27) | +0.40 | +0.40 | +0.062 [-0.468, +0.593] | +2.75 | 41 | 1.69 | -0.89 | 0 | 32 | +3.79 vs -4.57 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 75 / 29 | 27 (0/27) | -0.24 | -0.43 | +0.027 [-0.316, +0.371] | +2.40 | 43 | 1.28 | -1.93 | 0 | 50 | -2.58 vs -4.88 |
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 98 / 87 | 31 (3/28) | -0.95 | -1.12 | +0.191 [-0.444, +0.825] | +2.21 | 31 | 1.46 | -1.97 | 1 | 52 | -1.67 vs -5.55 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 88 / 20 | 10 (0/10) | -2.02 | -2.27 | +0.006 [-0.282, +0.294] | +2.08 | 39 | 0.96 | -3.74 | 0 | 51 | -4.11 vs -5.10 |
| `N119X13` 3 tutup turun berturut → kel | GAGAL | 375 / 128 | 34 (3/31) | -1.64 | -1.64 | -0.221 [-0.642, +0.200] | +1.95 | 47 | 0.73 | -3.03 | 0 | 39 | -4.15 vs -4.71 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 413 / 197 | 47 (4/43) | -1.31 | -1.58 | -0.001 [-0.279, +0.277] | +1.81 | 32 | 1.56 | -3.18 | 4 | 52 | +4.83 vs -5.55 |
| `N25X36` Supertrend + EMA + ADX>23 →  | GAGAL | 254 / 164 | 38 (3/35) | -1.11 | -1.11 | -0.025 [-0.363, +0.315] | +1.77 | 35 | 1.33 | -2.96 | 0 | 39 | +4.85 vs -4.71 |
| `N124X36` Episodic pivot gap 8-10% → k | BELUM CUKUP | 78 / 41 | 22 (0/22) | -0.07 | -0.07 | -0.051 [-0.469, +0.368] | +1.57 | 32 | 2.09 | -2.31 | 0 | 39 | -6.37 vs -4.71 |
| `M15` Break & Retest + Henti ATR | GAGAL | 617 / 494 | 51 (4/47) | -0.95 | -1.08 | -0.019 [-0.320, +0.281] | +1.53 | 30 | 1.69 | -2.42 | 8 | 52 | -4.96 vs -5.55 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 214 / 89 | 39 (4/35) | -1.12 | -1.34 | +0.033 [-0.226, +0.293] | +1.43 | 31 | 1.73 | -3.74 | 1 | 52 | -0.90 vs -5.55 |
| `N45X36` Undur EMA21 cerun positif →  | GAGAL | 558 / 329 | 38 (3/35) | -1.18 | -1.18 | -0.107 [-0.548, +0.334] | +1.38 | 30 | 1.55 | -2.76 | 0 | 39 | -2.76 vs -4.71 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 538 / 211 | 47 (4/43) | -1.52 | -1.78 | +0.009 [-0.281, +0.299] | +1.33 | 33 | 1.36 | -3.26 | 0 | 52 | -3.18 vs -5.55 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 521 / 381 | 49 (4/45) | -1.34 | -1.46 | +0.021 [-0.276, +0.319] | +1.32 | 30 | 1.60 | -3.03 | 4 | 52 | +6.84 vs -5.55 |
| `N66X36` 52w tinggi + pengesahan 1% → | GAGAL | 64 / 22 | 22 (1/21) | -0.86 | -0.86 | -0.051 [-0.484, +0.381] | +1.26 | 44 | 1.08 | -3.11 | 0 | 38 | -5.36 vs -4.88 |
| `N40X36` OBV tinggi baharu + MA50 → k | GAGAL | 259 / 111 | 38 (3/35) | -1.16 | -1.16 | -0.026 [-0.405, +0.352] | +1.25 | 32 | 1.48 | -2.60 | 0 | 39 | -6.29 vs -4.71 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 329 / 286 | 46 (3/43) | -0.98 | -1.37 | +0.044 [-0.272, +0.359] | +1.24 | 23 | 2.19 | -2.33 | 44 | 52 | +6.86 vs -5.55 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

