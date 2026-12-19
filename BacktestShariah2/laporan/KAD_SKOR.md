# Kad skor keputusan (satu jawapan)

Dijana 2026-12-19 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-07 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 44; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (45 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **82,236 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 45 hari beli (rejim ON 1, OFF 44); 36,141 posisi isian bina semula dan 193 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-18.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 99 |
| BELUM CUKUP | 130 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 123 hari beli langsung (ada 45) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 44). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-07 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 45); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur  | BELUM CUKUP | 34 / 29 | 19 (0/19) | -1.58 | -1.72 | -0.164 [-0.696, +0.368] | +3.60 | 44 | 0.86 | -3.34 | 0 | 44 | +1.98 vs -5.73 |
| `N53X36` Supertrend + ADX>25 → keluar | GAGAL | 210 / 138 | 31 (0/31) | -0.62 | -0.62 | +0.040 [-0.345, +0.425] | +2.86 | 35 | 1.60 | -3.01 | 0 | 32 | -3.48 vs -5.43 |
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 75 / 69 | 25 (1/24) | -0.93 | -1.16 | +0.242 [-0.490, +0.975] | +2.61 | 37 | 1.17 | -1.97 | 1 | 45 | -0.87 vs -6.17 |
| `N201X36` MA20 silang MA50 atas MA50 x | GAGAL | 76 / 29 | 23 (0/23) | +1.16 | +1.16 | +0.078 [-0.608, +0.765] | +2.58 | 49 | 1.51 | -0.21 | 0 | 25 | +3.34 vs -5.40 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 99 / 75 | 30 (1/29) | -0.31 | -0.84 | +0.097 [-0.248, +0.442] | +2.55 | 32 | 1.92 | -1.95 | 6 | 45 | +7.47 vs -6.17 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 69 / 26 | 24 (0/24) | +0.14 | -0.05 | +0.045 [-0.362, +0.453] | +2.32 | 46 | 1.19 | -1.85 | 0 | 43 | -0.16 vs -5.52 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 84 / 19 | 9 (0/9) | -2.22 | -2.48 | +0.004 [-0.329, +0.337] | +2.18 | 33 | 1.10 | -4.03 | 0 | 44 | -5.02 vs -5.73 |
| `N202X36` RSI2<10 dalam trend naik x X | GAGAL | 176 / 94 | 22 (0/22) | -0.35 | -0.35 | -0.023 [-0.469, +0.423] | +1.79 | 34 | 1.71 | -1.72 | 0 | 25 | +2.62 vs -5.40 |
| `N25X36` Supertrend + EMA + ADX>23 →  | GAGAL | 226 / 147 | 31 (0/31) | -1.14 | -1.14 | -0.023 [-0.434, +0.388] | +1.79 | 32 | 1.53 | -3.07 | 0 | 32 | +4.31 vs -5.43 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 340 / 192 | 40 (1/39) | -1.47 | -1.80 | -0.000 [-0.319, +0.318] | +1.61 | 33 | 1.47 | -3.41 | 4 | 45 | +2.87 vs -6.17 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 201 / 85 | 34 (1/33) | -1.38 | -1.60 | +0.031 [-0.267, +0.329] | +1.60 | 34 | 1.44 | -3.84 | 1 | 45 | -2.81 vs -6.17 |
| `N119X13` 3 tutup turun berturut → kel | GAGAL | 353 / 112 | 28 (0/28) | -1.86 | -1.86 | -0.276 [-0.763, +0.212] | +1.54 | 46 | 0.69 | -3.22 | 0 | 32 | -6.20 vs -5.43 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 534 / 440 | 44 (1/43) | -0.52 | -0.65 | +0.029 [-0.326, +0.384] | +1.49 | 35 | 1.57 | -2.02 | 7 | 45 | -4.89 vs -6.17 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 426 / 201 | 40 (1/39) | -1.69 | -2.01 | +0.013 [-0.318, +0.344] | +1.47 | 34 | 1.31 | -3.56 | 0 | 45 | -3.70 vs -6.17 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 477 / 364 | 42 (1/41) | -1.67 | -1.80 | +0.007 [-0.332, +0.346] | +1.40 | 29 | 1.50 | -3.28 | 4 | 45 | +5.31 vs -6.17 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 289 / 269 | 40 (1/39) | -1.12 | -1.53 | +0.050 [-0.318, +0.417] | +1.32 | 22 | 2.20 | -2.49 | 41 | 45 | +4.56 vs -6.17 |
| `N24X36` Supertrend(10,3) + ADX>20 →  | GAGAL | 336 / 248 | 32 (0/32) | -1.37 | -1.37 | -0.091 [-0.583, +0.401] | +1.30 | 32 | 1.39 | -3.41 | 0 | 32 | -4.33 vs -5.43 |
| `M127` Slingshot Bullish | BELUM CUKUP | 128 / 115 | 28 (1/27) | -2.52 | -3.05 | -0.185 [-0.527, +0.156] | +1.15 | 11 | 1.87 | -3.33 | 31 | 45 | -7.30 vs -6.17 |
| `M134` First Kiss After Daylight (L | BELUM CUKUP | 111 / 77 | 35 (1/34) | -2.25 | -2.60 | -0.023 [-0.348, +0.302] | +1.09 | 26 | 1.58 | -4.19 | 3 | 45 | -5.70 vs -6.17 |
| `N42X15` Lonjakan volum 2x → ekori Ch | BELUM CUKUP | 289 / 0 | 31 (0/31) | +0.16 | +0.16 | -0.087 [-0.700, +0.525] | +1.07 | 44 | 1.33 | -2.05 | 0 | 32 | +3.44 vs -5.43 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

