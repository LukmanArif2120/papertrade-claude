# Kad skor keputusan (satu jawapan)

Dijana 2026-12-24 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-06 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 47; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (48 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **90,107 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 48 hari beli (rejim ON 1, OFF 47); 36,141 posisi isian bina semula dan 194 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-23.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 102 |
| BELUM CUKUP | 127 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 122 hari beli langsung (ada 48) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 47). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-06 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 48); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur  | BELUM CUKUP | 37 / 29 | 21 (0/21) | -1.73 | -1.86 | -0.215 [-0.718, +0.287] | +3.55 | 43 | 0.82 | -3.17 | 0 | 47 | +1.01 vs -5.72 |
| `N53X36` Supertrend + ADX>25 → keluar | GAGAL | 219 / 143 | 34 (0/34) | -0.59 | -0.59 | +0.038 [-0.312, +0.388] | +3.03 | 35 | 1.58 | -2.89 | 0 | 35 | -3.76 vs -5.41 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 110 / 78 | 33 (1/32) | -0.12 | -0.60 | +0.103 [-0.222, +0.428] | +2.85 | 33 | 1.98 | -1.86 | 6 | 48 | +7.72 vs -6.16 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 75 / 27 | 27 (0/27) | -0.23 | -0.41 | +0.030 [-0.343, +0.404] | +2.61 | 48 | 1.03 | -1.97 | 0 | 46 | -1.10 vs -5.51 |
| `N201X36` MA20 silang MA50 atas MA50 x | GAGAL | 101 / 29 | 26 (0/26) | +0.74 | +0.74 | +0.067 [-0.538, +0.672] | +2.52 | 47 | 1.47 | -0.75 | 0 | 28 | +3.72 vs -5.39 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 88 / 20 | 10 (0/10) | -2.07 | -2.32 | +0.005 [-0.306, +0.316] | +2.18 | 41 | 0.80 | -3.59 | 0 | 47 | -4.83 vs -5.72 |
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 88 / 75 | 28 (1/27) | -0.82 | -1.01 | +0.227 [-0.458, +0.912] | +2.04 | 34 | 1.36 | -1.94 | 1 | 48 | -0.88 vs -6.16 |
| `N119X13` 3 tutup turun berturut → kel | GAGAL | 362 / 119 | 30 (0/30) | -1.48 | -1.48 | -0.237 [-0.697, +0.223] | +1.98 | 48 | 0.72 | -2.84 | 0 | 35 | -5.10 vs -5.41 |
| `N25X36` Supertrend + EMA + ADX>23 →  | GAGAL | 238 / 152 | 34 (0/34) | -1.06 | -1.06 | -0.019 [-0.397, +0.358] | +1.89 | 33 | 1.52 | -2.92 | 0 | 35 | +5.02 vs -5.41 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 365 / 194 | 43 (1/42) | -1.23 | -1.54 | +0.006 [-0.294, +0.306] | +1.71 | 35 | 1.39 | -3.16 | 4 | 48 | +3.34 vs -6.16 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 579 / 463 | 47 (1/46) | -0.75 | -0.87 | +0.005 [-0.319, +0.328] | +1.62 | 33 | 1.55 | -2.19 | 7 | 48 | -5.86 vs -6.16 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 203 / 88 | 35 (1/34) | -1.28 | -1.52 | +0.032 [-0.247, +0.312] | +1.47 | 35 | 1.41 | -3.76 | 1 | 48 | -3.05 vs -6.16 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 440 / 211 | 43 (1/42) | -1.40 | -1.71 | +0.021 [-0.292, +0.334] | +1.41 | 38 | 1.18 | -3.22 | 0 | 48 | -4.08 vs -6.16 |
| `N202X36` RSI2<10 dalam trend naik x X | GAGAL | 177 / 99 | 23 (0/23) | -0.34 | -0.34 | -0.019 [-0.416, +0.377] | +1.41 | 36 | 1.57 | -1.71 | 0 | 28 | +3.59 vs -5.39 |
| `N40X36` OBV tinggi baharu + MA50 → k | GAGAL | 237 / 99 | 34 (0/34) | -1.04 | -1.04 | -0.020 [-0.441, +0.401] | +1.40 | 37 | 1.23 | -2.43 | 0 | 35 | -6.47 vs -5.41 |
| `N124X36` Episodic pivot gap 8-10% → k | BELUM CUKUP | 78 / 41 | 22 (0/22) | +0.19 | +0.19 | -0.042 [-0.511, +0.426] | +1.37 | 37 | 1.75 | -1.96 | 0 | 35 | -6.42 vs -5.41 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 317 / 278 | 43 (1/42) | -1.04 | -1.42 | +0.045 [-0.298, +0.388] | +1.37 | 24 | 2.03 | -2.33 | 43 | 48 | +6.07 vs -6.16 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 497 / 371 | 45 (1/44) | -1.43 | -1.56 | +0.021 [-0.301, +0.342] | +1.36 | 31 | 1.46 | -3.03 | 4 | 48 | +6.83 vs -6.16 |
| `N66X36` 52w tinggi + pengesahan 1% → | GAGAL | 62 / 22 | 21 (0/21) | -1.34 | -1.34 | -0.077 [-0.557, +0.404] | +1.26 | 50 | 0.75 | -3.52 | 0 | 34 | -3.45 vs -5.66 |
| `N24X36` Supertrend(10,3) + ADX>20 →  | GAGAL | 363 / 263 | 35 (0/35) | -1.14 | -1.14 | -0.070 [-0.527, +0.388] | +1.22 | 34 | 1.39 | -3.16 | 0 | 35 | -3.61 vs -5.41 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

