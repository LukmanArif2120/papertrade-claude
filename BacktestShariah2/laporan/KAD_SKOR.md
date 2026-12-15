# Kad skor keputusan (satu jawapan)

Dijana 2026-12-15 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-06 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 40; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (41 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **75,449 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 41 hari beli (rejim ON 1, OFF 40); 36,141 posisi isian bina semula dan 193 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-14.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 109 |
| BELUM CUKUP | 120 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 122 hari beli langsung (ada 41) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 40). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-06 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 41); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 71 / 68 | 24 (1/23) | -1.12 | -1.35 | +0.234 [-0.570, +1.038] | +3.22 | 35 | 1.18 | -2.23 | 1 | 41 | -1.83 vs -9.58 |
| `N53X36` Supertrend + ADX>25 → keluar | GAGAL | 200 / 115 | 27 (0/27) | -1.28 | -1.28 | -0.009 [-0.427, +0.409] | +2.92 | 32 | 1.46 | -3.46 | 0 | 28 | -5.73 vs -9.31 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 95 / 64 | 29 (1/28) | -0.77 | -1.31 | +0.062 [-0.295, +0.418] | +2.70 | 32 | 1.72 | -2.06 | 6 | 41 | +5.25 vs -9.58 |
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur  | BELUM CUKUP | 34 / 25 | 19 (0/19) | -2.56 | -2.70 | -0.311 [-0.827, +0.205] | +2.54 | 41 | 0.66 | -3.71 | 0 | 40 | -2.30 vs -9.13 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 68 / 21 | 23 (0/23) | -2.08 | -2.28 | -0.035 [-0.463, +0.392] | +2.44 | 43 | 0.81 | -3.58 | 0 | 39 | -3.99 vs -8.90 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 84 / 18 | 9 (0/9) | -2.71 | -2.96 | -0.012 [-0.362, +0.338] | +2.07 | 32 | 0.95 | -4.24 | 0 | 40 | -6.34 vs -9.13 |
| `N25X36` Supertrend + EMA + ADX>23 →  | GAGAL | 215 / 122 | 27 (0/27) | -2.16 | -2.16 | -0.115 [-0.538, +0.308] | +1.89 | 28 | 1.25 | -3.71 | 0 | 28 | -0.34 vs -9.31 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 195 / 58 | 31 (1/30) | -2.28 | -2.44 | -0.004 [-0.313, +0.304] | +1.82 | 28 | 1.47 | -4.19 | 1 | 41 | -4.93 vs -9.58 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 332 / 160 | 37 (1/36) | -2.43 | -2.76 | -0.049 [-0.382, +0.284] | +1.72 | 32 | 1.19 | -4.13 | 4 | 41 | +0.33 vs -9.58 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 473 / 414 | 40 (1/39) | -1.29 | -1.44 | -0.067 [-0.430, +0.296] | +1.60 | 28 | 1.63 | -2.77 | 7 | 41 | -7.19 vs -9.58 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 419 / 158 | 37 (1/36) | -3.01 | -3.30 | -0.041 [-0.388, +0.305] | +1.54 | 30 | 1.12 | -4.60 | 0 | 41 | -4.88 vs -9.58 |
| `N119X13` 3 tutup turun berturut → kel | GAGAL | 339 / 103 | 24 (0/24) | -2.52 | -2.52 | -0.344 [-0.885, +0.196] | +1.50 | 43 | 0.62 | -3.80 | 0 | 28 | -10.00 vs -9.31 |
| `N24X36` Supertrend(10,3) + ADX>20 →  | GAGAL | 301 / 207 | 28 (0/28) | -2.31 | -2.31 | -0.186 [-0.715, +0.343] | +1.46 | 27 | 1.33 | -4.14 | 0 | 28 | -5.71 vs -9.31 |
| `M18` EMA9/21 Pullback | GAGAL | 717 / 660 | 41 (1/40) | -0.90 | -1.27 | -0.077 [-0.390, +0.235] | +1.46 | 22 | 2.17 | -1.90 | 167 | 41 | -10.00 vs -9.58 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 458 / 299 | 38 (1/37) | -1.76 | -1.89 | -0.005 [-0.361, +0.352] | +1.44 | 30 | 1.40 | -3.24 | 4 | 41 | +0.13 vs -9.58 |
| `N40X16` OBV tinggi baharu + MA50 → k | BELUM CUKUP | 200 / 106 | 28 (0/28) | -2.37 | -2.37 | -0.131 [-0.674, +0.413] | +1.27 | 30 | 0.86 | -3.32 | 0 | 28 | -5.23 vs -9.31 |
| `M134` First Kiss After Daylight (L | BELUM CUKUP | 103 / 64 | 31 (1/30) | -3.61 | -3.93 | -0.105 [-0.433, +0.222] | +1.24 | 15 | 2.00 | -5.53 | 3 | 41 | -6.98 vs -9.58 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 281 / 251 | 37 (1/36) | -1.37 | -1.77 | -0.009 [-0.399, +0.381] | +1.24 | 22 | 2.02 | -2.58 | 41 | 41 | +1.38 vs -9.58 |
| `N40X36` OBV tinggi baharu + MA50 → k | GAGAL | 159 / 71 | 28 (0/28) | -2.45 | -2.45 | -0.084 [-0.588, +0.420] | +1.20 | 24 | 1.39 | -3.98 | 0 | 28 | -8.34 vs -9.31 |
| `N16X13` RSI2<10 tanpa penapis → kelu | GAGAL | 380 / 23 | 26 (0/26) | -3.59 | -3.59 | -0.298 [-0.829, +0.232] | +1.03 | 29 | 0.95 | -5.02 | 0 | 28 | -10.00 vs -9.31 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

