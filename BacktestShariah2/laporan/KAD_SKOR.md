# Kad skor keputusan (satu jawapan)

Dijana 2026-12-22 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-08 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 45; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (46 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **86,025 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 46 hari beli (rejim ON 1, OFF 45); 36,141 posisi isian bina semula dan 193 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-21.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 100 |
| BELUM CUKUP | 129 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 124 hari beli langsung (ada 46) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 45). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-08 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 46); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur  | BELUM CUKUP | 35 / 29 | 20 (0/20) | -1.78 | -1.92 | -0.190 [-0.698, +0.318] | +3.60 | 43 | 0.85 | -3.33 | 0 | 45 | +1.14 vs -4.84 |
| `N53X36` Supertrend + ADX>25 → keluar | GAGAL | 213 / 138 | 32 (0/32) | -0.49 | -0.49 | +0.049 [-0.328, +0.426] | +2.95 | 34 | 1.69 | -2.87 | 0 | 33 | -2.47 vs -4.41 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 70 / 26 | 25 (0/25) | -0.03 | -0.22 | +0.039 [-0.356, +0.433] | +2.63 | 44 | 1.25 | -1.90 | 0 | 44 | -0.99 vs -4.62 |
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 79 / 69 | 26 (1/25) | -0.83 | -1.04 | +0.247 [-0.470, +0.963] | +2.61 | 38 | 1.17 | -1.82 | 1 | 46 | -0.41 vs -5.29 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 100 / 75 | 31 (1/30) | -0.17 | -0.69 | +0.105 [-0.235, +0.446] | +2.55 | 33 | 1.94 | -1.82 | 6 | 46 | +7.48 vs -5.29 |
| `N201X36` MA20 silang MA50 atas MA50 x | GAGAL | 85 / 29 | 24 (0/24) | +1.48 | +1.48 | +0.100 [-0.577, +0.778] | +2.43 | 48 | 1.70 | -0.02 | 0 | 26 | +4.04 vs -4.22 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 88 / 20 | 10 (0/10) | -2.17 | -2.42 | +0.003 [-0.322, +0.327] | +2.18 | 33 | 1.11 | -3.86 | 0 | 45 | -5.05 vs -4.84 |
| `N25X36` Supertrend + EMA + ADX>23 →  | GAGAL | 230 / 147 | 32 (0/32) | -0.97 | -0.97 | -0.011 [-0.418, +0.397] | +1.82 | 33 | 1.53 | -2.89 | 0 | 33 | +5.00 vs -4.41 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 350 / 192 | 41 (1/40) | -1.32 | -1.64 | +0.005 [-0.309, +0.318] | +1.79 | 35 | 1.37 | -3.29 | 4 | 46 | +3.65 vs -5.29 |
| `N202X36` RSI2<10 dalam trend naik x X | GAGAL | 176 / 95 | 22 (0/22) | -0.32 | -0.32 | -0.019 [-0.448, +0.410] | +1.70 | 35 | 1.69 | -1.70 | 0 | 26 | +3.05 vs -4.22 |
| `N119X13` 3 tutup turun berturut → kel | GAGAL | 353 / 116 | 28 (0/28) | -1.79 | -1.79 | -0.264 [-0.741, +0.213] | +1.60 | 44 | 0.76 | -3.16 | 0 | 33 | -5.99 vs -4.41 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 555 / 441 | 45 (1/44) | -0.43 | -0.56 | +0.036 [-0.316, +0.387] | +1.55 | 35 | 1.61 | -1.90 | 7 | 46 | -4.62 vs -5.29 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 203 / 86 | 35 (1/34) | -1.41 | -1.63 | +0.029 [-0.262, +0.320] | +1.50 | 34 | 1.39 | -3.80 | 1 | 46 | -2.67 vs -5.29 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 431 / 205 | 41 (1/40) | -1.52 | -1.83 | +0.018 [-0.308, +0.345] | +1.48 | 36 | 1.24 | -3.38 | 0 | 46 | -3.42 vs -5.29 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 478 / 366 | 43 (1/42) | -1.55 | -1.69 | +0.016 [-0.318, +0.350] | +1.41 | 30 | 1.50 | -3.18 | 4 | 46 | +7.15 vs -5.29 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 305 / 270 | 41 (1/40) | -1.02 | -1.40 | +0.058 [-0.306, +0.422] | +1.40 | 24 | 2.09 | -2.38 | 41 | 46 | +5.17 vs -5.29 |
| `N24X36` Supertrend(10,3) + ADX>20 →  | GAGAL | 344 / 250 | 33 (0/33) | -1.16 | -1.16 | -0.070 [-0.558, +0.418] | +1.29 | 33 | 1.43 | -3.25 | 0 | 33 | -3.90 vs -4.41 |
| `N40X36` OBV tinggi baharu + MA50 → k | GAGAL | 212 / 94 | 32 (0/32) | -1.01 | -1.01 | -0.014 [-0.465, +0.437] | +1.19 | 34 | 1.42 | -2.52 | 0 | 33 | -7.14 vs -4.41 |
| `M18` EMA9/21 Pullback | GAGAL | 755 / 702 | 46 (1/45) | -0.57 | -0.93 | +0.015 [-0.294, +0.323] | +1.18 | 24 | 2.34 | -1.62 | 168 | 46 | -5.70 vs -5.29 |
| `M127` Slingshot Bullish | BELUM CUKUP | 128 / 115 | 28 (1/27) | -2.58 | -3.12 | -0.194 [-0.527, +0.139] | +1.15 | 9 | 2.33 | -3.40 | 31 | 46 | -7.58 vs -5.29 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

