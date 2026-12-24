# Kad skor keputusan (satu jawapan)

Dijana 2026-12-24 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-08 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 46; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-09

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (48 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **88,428 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 47 hari beli (rejim ON 1, OFF 46); 36,141 posisi isian bina semula dan 194 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-22.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 103 |
| BELUM CUKUP | 126 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 124 hari beli langsung (ada 47) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 46). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-08 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 48); ~2027-04-09. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur  | BELUM CUKUP | 35 / 29 | 20 (0/20) | -1.86 | -1.99 | -0.195 [-0.691, +0.300] | +3.60 | 43 | 0.82 | -3.34 | 0 | 47 | +1.03 vs -5.72 |
| `N53X36` Supertrend + ADX>25 → keluar | GAGAL | 217 / 140 | 33 (0/33) | -0.63 | -0.63 | +0.037 [-0.324, +0.397] | +2.96 | 35 | 1.58 | -2.92 | 0 | 35 | -3.76 vs -5.41 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 109 / 75 | 32 (1/31) | -0.26 | -0.74 | +0.097 [-0.233, +0.427] | +2.85 | 32 | 1.96 | -1.94 | 6 | 48 | +7.07 vs -6.16 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 72 / 27 | 26 (0/26) | -0.53 | -0.72 | +0.021 [-0.359, +0.402] | +2.63 | 40 | 1.33 | -2.36 | 0 | 46 | -1.10 vs -5.51 |
| `N201X36` MA20 silang MA50 atas MA50 x | GAGAL | 96 / 29 | 25 (0/25) | +0.55 | +0.55 | +0.059 [-0.567, +0.684] | +2.60 | 44 | 1.54 | -0.82 | 0 | 28 | +3.57 vs -5.39 |
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 83 / 73 | 27 (1/26) | -0.88 | -1.08 | +0.230 [-0.469, +0.930] | +2.31 | 34 | 1.37 | -2.05 | 1 | 48 | -1.04 vs -6.16 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 88 / 20 | 10 (0/10) | -2.41 | -2.66 | -0.004 [-0.320, +0.312] | +2.18 | 34 | 0.99 | -4.00 | 0 | 47 | -5.15 vs -5.72 |
| `N119X13` 3 tutup turun berturut → kel | GAGAL | 355 / 118 | 29 (0/29) | -1.75 | -1.75 | -0.255 [-0.721, +0.211] | +1.97 | 45 | 0.76 | -3.11 | 0 | 35 | -5.10 vs -5.41 |
| `N25X36` Supertrend + EMA + ADX>23 →  | GAGAL | 233 / 150 | 33 (0/33) | -1.14 | -1.14 | -0.024 [-0.411, +0.363] | +1.87 | 34 | 1.42 | -3.03 | 0 | 35 | +5.02 vs -5.41 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 361 / 193 | 42 (1/41) | -1.43 | -1.75 | -0.002 [-0.306, +0.302] | +1.78 | 34 | 1.39 | -3.36 | 4 | 48 | +3.34 vs -6.16 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 571 / 444 | 46 (1/45) | -0.85 | -0.98 | -0.003 [-0.333, +0.326] | +1.52 | 31 | 1.64 | -2.31 | 7 | 48 | -5.82 vs -6.16 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 203 / 88 | 35 (1/34) | -1.52 | -1.75 | +0.025 [-0.259, +0.308] | +1.47 | 34 | 1.42 | -3.93 | 1 | 48 | -3.08 vs -6.16 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 435 / 209 | 42 (1/41) | -1.74 | -2.05 | +0.009 [-0.306, +0.325] | +1.45 | 35 | 1.23 | -3.57 | 0 | 48 | -4.08 vs -6.16 |
| `N202X36` RSI2<10 dalam trend naik x X | GAGAL | 176 / 96 | 22 (0/22) | -0.51 | -0.51 | -0.033 [-0.441, +0.376] | +1.45 | 34 | 1.62 | -1.88 | 0 | 28 | +3.53 vs -5.39 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 307 / 275 | 42 (1/41) | -1.10 | -1.49 | +0.041 [-0.309, +0.391] | +1.39 | 23 | 2.11 | -2.43 | 42 | 48 | +6.07 vs -6.16 |
| `N40X36` OBV tinggi baharu + MA50 → k | GAGAL | 227 / 97 | 33 (0/33) | -1.33 | -1.33 | -0.032 [-0.463, +0.399] | +1.39 | 34 | 1.25 | -2.78 | 0 | 35 | -6.53 vs -5.41 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 491 / 368 | 44 (1/43) | -1.50 | -1.63 | +0.017 [-0.310, +0.345] | +1.38 | 29 | 1.58 | -3.13 | 4 | 48 | +6.83 vs -6.16 |
| `N40X16` OBV tinggi baharu + MA50 → k | BELUM CUKUP | 266 / 146 | 34 (0/34) | -0.96 | -0.96 | -0.036 [-0.514, +0.442] | +1.22 | 40 | 1.05 | -2.29 | 0 | 35 | -0.76 vs -5.41 |
| `N24X36` Supertrend(10,3) + ADX>20 →  | GAGAL | 352 / 257 | 34 (0/34) | -1.26 | -1.26 | -0.080 [-0.548, +0.388] | +1.19 | 33 | 1.40 | -3.29 | 0 | 35 | -3.66 vs -5.41 |
| `M18` EMA9/21 Pullback | GAGAL | 762 / 707 | 47 (1/46) | -0.64 | -0.99 | -0.003 [-0.295, +0.289] | +1.19 | 24 | 2.35 | -1.71 | 169 | 48 | -5.90 vs -6.16 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

