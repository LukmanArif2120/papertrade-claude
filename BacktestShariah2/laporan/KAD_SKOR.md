# Kad skor keputusan (satu jawapan)

Dijana 2026-12-18 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-06 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 43; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (44 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **79,177 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 44 hari beli (rejim ON 1, OFF 43); 36,141 posisi isian bina semula dan 193 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-17.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 105 |
| BELUM CUKUP | 124 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 122 hari beli langsung (ada 44) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 43). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-06 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 44); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur  | BELUM CUKUP | 34 / 29 | 19 (0/19) | -1.72 | -1.86 | -0.188 [-0.716, +0.340] | +3.60 | 44 | 0.83 | -3.45 | 0 | 43 | +1.52 vs -6.74 |
| `N53X36` Supertrend + ADX>25 → keluar | GAGAL | 208 / 137 | 30 (0/30) | -0.87 | -0.87 | +0.021 [-0.367, +0.409] | +2.95 | 33 | 1.60 | -3.37 | 0 | 31 | -3.89 vs -6.58 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 95 / 74 | 29 (1/28) | -0.88 | -1.43 | +0.055 [-0.289, +0.399] | +2.66 | 29 | 1.84 | -2.30 | 6 | 44 | +5.48 vs -7.18 |
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 75 / 69 | 25 (1/24) | -1.04 | -1.26 | +0.219 [-0.530, +0.969] | +2.59 | 36 | 1.18 | -2.08 | 1 | 44 | -1.64 vs -7.18 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 69 / 26 | 24 (0/24) | -0.69 | -0.88 | +0.017 [-0.386, +0.419] | +2.44 | 41 | 1.27 | -2.76 | 0 | 42 | -0.25 vs -6.53 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 84 / 19 | 9 (0/9) | -2.99 | -3.25 | -0.019 [-0.356, +0.318] | +2.08 | 29 | 1.12 | -4.75 | 0 | 43 | -6.29 vs -6.74 |
| `N25X36` Supertrend + EMA + ADX>23 →  | GAGAL | 222 / 147 | 30 (0/30) | -1.63 | -1.63 | -0.065 [-0.461, +0.332] | +1.84 | 30 | 1.45 | -3.53 | 0 | 31 | +1.63 vs -6.58 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 199 / 85 | 33 (1/32) | -2.07 | -2.29 | +0.006 [-0.291, +0.304] | +1.79 | 30 | 1.48 | -4.35 | 1 | 44 | -4.04 vs -7.18 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 337 / 191 | 39 (1/38) | -2.00 | -2.33 | -0.025 [-0.342, +0.290] | +1.75 | 31 | 1.44 | -3.89 | 4 | 44 | +1.97 vs -7.18 |
| `N119X13` 3 tutup turun berturut → kel | GAGAL | 350 / 108 | 27 (0/27) | -2.41 | -2.41 | -0.310 [-0.803, +0.182] | +1.58 | 42 | 0.71 | -3.90 | 0 | 31 | -7.90 vs -6.58 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 504 / 437 | 43 (1/42) | -0.78 | -0.92 | +0.004 [-0.342, +0.349] | +1.49 | 31 | 1.71 | -2.31 | 7 | 44 | -5.53 vs -7.18 |
| `N24X36` Supertrend(10,3) + ADX>20 →  | GAGAL | 328 / 244 | 31 (0/31) | -1.63 | -1.63 | -0.119 [-0.611, +0.373] | +1.48 | 31 | 1.39 | -3.71 | 0 | 31 | -3.82 vs -6.58 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 471 / 358 | 41 (1/40) | -2.00 | -2.13 | -0.018 [-0.363, +0.326] | +1.43 | 28 | 1.46 | -3.55 | 4 | 44 | +3.23 vs -7.18 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 426 / 195 | 40 (1/39) | -2.34 | -2.65 | -0.013 [-0.341, +0.315] | +1.29 | 31 | 1.31 | -4.15 | 0 | 44 | -4.62 vs -7.18 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 286 / 268 | 39 (1/38) | -1.25 | -1.65 | +0.018 [-0.346, +0.382] | +1.29 | 21 | 2.23 | -2.57 | 41 | 44 | +2.84 vs -7.18 |
| `M134` First Kiss After Daylight (L | BELUM CUKUP | 107 / 77 | 34 (1/33) | -2.75 | -3.11 | -0.052 [-0.362, +0.259] | +1.23 | 22 | 1.76 | -4.67 | 3 | 44 | -5.84 vs -7.18 |
| `M127` Slingshot Bullish | BELUM CUKUP | 127 / 114 | 27 (1/26) | -2.66 | -3.20 | -0.213 [-0.563, +0.137] | +1.12 | 10 | 1.69 | -3.41 | 31 | 44 | -7.79 vs -7.18 |
| `N40X36` OBV tinggi baharu + MA50 → k | GAGAL | 170 / 91 | 30 (0/30) | -1.88 | -1.88 | -0.050 [-0.514, +0.413] | +1.12 | 26 | 1.62 | -3.70 | 0 | 31 | -7.47 vs -6.58 |
| `M18` EMA9/21 Pullback | GAGAL | 742 / 692 | 44 (1/43) | -0.72 | -1.08 | -0.023 [-0.320, +0.274] | +1.07 | 23 | 2.29 | -1.75 | 168 | 44 | -5.62 vs -7.18 |
| `N40X16` OBV tinggi baharu + MA50 → k | BELUM CUKUP | 212 / 124 | 31 (0/31) | -1.55 | -1.55 | -0.068 [-0.571, +0.435] | +1.04 | 34 | 1.15 | -2.95 | 0 | 31 | -1.51 vs -6.58 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

