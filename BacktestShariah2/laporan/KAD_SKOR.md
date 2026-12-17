# Kad skor keputusan (satu jawapan)

Dijana 2026-12-17 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-06 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 42; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (43 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **77,278 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 43 hari beli (rejim ON 1, OFF 42); 36,141 posisi isian bina semula dan 193 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-16.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 109 |
| BELUM CUKUP | 120 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 122 hari beli langsung (ada 43) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 42). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-06 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 43); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur  | BELUM CUKUP | 34 / 28 | 19 (0/19) | -1.73 | -1.87 | -0.194 [-0.730, +0.343] | +3.60 | 44 | 0.82 | -3.40 | 0 | 42 | +1.50 vs -8.86 |
| `N53X36` Supertrend + ADX>25 → keluar | GAGAL | 205 / 127 | 29 (0/29) | -1.47 | -1.47 | -0.025 [-0.419, +0.369] | +2.75 | 28 | 1.74 | -3.83 | 0 | 30 | -6.85 vs -8.99 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 95 / 73 | 29 (1/28) | -1.09 | -1.64 | +0.037 [-0.321, +0.396] | +2.63 | 27 | 1.91 | -2.54 | 6 | 43 | +5.01 vs -9.28 |
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 71 / 68 | 24 (1/23) | -1.14 | -1.37 | +0.213 [-0.555, +0.982] | +2.61 | 35 | 1.19 | -2.25 | 1 | 43 | -1.98 vs -9.28 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 68 / 26 | 23 (0/23) | -1.55 | -1.75 | -0.015 [-0.420, +0.391] | +2.44 | 35 | 1.33 | -3.55 | 0 | 41 | -2.19 vs -8.65 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 84 / 19 | 9 (0/9) | -3.58 | -3.84 | -0.038 [-0.388, +0.312] | +2.07 | 25 | 1.12 | -5.30 | 0 | 42 | -7.34 vs -8.86 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 196 / 83 | 32 (1/31) | -2.79 | -3.02 | -0.020 [-0.329, +0.289] | +1.81 | 25 | 1.57 | -5.02 | 1 | 43 | -5.30 vs -9.28 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 334 / 179 | 38 (1/37) | -2.62 | -2.96 | -0.055 [-0.380, +0.271] | +1.67 | 28 | 1.43 | -4.51 | 4 | 43 | +0.83 vs -9.28 |
| `N25X36` Supertrend + EMA + ADX>23 →  | GAGAL | 219 / 137 | 29 (0/29) | -2.21 | -2.21 | -0.113 [-0.510, +0.285] | +1.67 | 27 | 1.35 | -3.87 | 0 | 30 | -0.18 vs -8.99 |
| `N119X13` 3 tutup turun berturut → kel | GAGAL | 348 / 104 | 26 (0/26) | -3.11 | -3.11 | -0.355 [-0.868, +0.158] | +1.54 | 39 | 0.68 | -4.63 | 0 | 30 | -9.22 vs -8.99 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 424 / 186 | 39 (1/38) | -3.22 | -3.54 | -0.048 [-0.386, +0.290] | +1.47 | 27 | 1.27 | -5.02 | 0 | 43 | -5.92 vs -9.28 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 468 / 352 | 40 (1/39) | -2.21 | -2.35 | -0.036 [-0.394, +0.323] | +1.47 | 26 | 1.44 | -3.73 | 4 | 43 | +1.22 vs -9.28 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 484 / 432 | 42 (1/41) | -1.15 | -1.29 | -0.046 [-0.387, +0.295] | +1.46 | 29 | 1.65 | -2.64 | 7 | 43 | -6.92 vs -9.28 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 282 / 262 | 38 (1/37) | -1.36 | -1.77 | -0.008 [-0.380, +0.364] | +1.45 | 22 | 2.06 | -2.65 | 41 | 43 | +1.79 vs -9.28 |
| `M18` EMA9/21 Pullback | GAGAL | 727 / 689 | 43 (1/42) | -0.88 | -1.25 | -0.068 [-0.365, +0.228] | +1.35 | 22 | 2.30 | -1.90 | 167 | 43 | -7.75 vs -9.28 |
| `N24X36` Supertrend(10,3) + ADX>20 →  | GAGAL | 317 / 229 | 30 (0/30) | -2.16 | -2.16 | -0.170 [-0.664, +0.323] | +1.30 | 28 | 1.32 | -4.10 | 0 | 30 | -5.54 vs -8.99 |
| `M134` First Kiss After Daylight (L | BELUM CUKUP | 105 / 75 | 33 (1/32) | -3.51 | -3.87 | -0.104 [-0.412, +0.204] | +1.17 | 16 | 1.89 | -5.46 | 3 | 43 | -6.85 vs -9.28 |
| `N40X36` OBV tinggi baharu + MA50 → k | GAGAL | 163 / 84 | 29 (0/29) | -2.70 | -2.70 | -0.095 [-0.573, +0.383] | +1.14 | 20 | 1.79 | -4.55 | 0 | 30 | -8.58 vs -8.99 |
| `N40X16` OBV tinggi baharu + MA50 → k | BELUM CUKUP | 205 / 121 | 30 (0/30) | -2.44 | -2.44 | -0.130 [-0.641, +0.381] | +1.12 | 29 | 1.00 | -3.73 | 0 | 30 | -3.96 vs -8.99 |
| `M127` Slingshot Bullish | BELUM CUKUP | 126 / 114 | 26 (1/25) | -2.69 | -3.23 | -0.221 [-0.583, +0.141] | +1.12 | 8 | 2.20 | -3.46 | 31 | 43 | -8.37 vs -9.28 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

