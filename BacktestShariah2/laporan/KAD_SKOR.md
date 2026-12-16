# Kad skor keputusan (satu jawapan)

Dijana 2026-12-16 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-05 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 41; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (42 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **76,362 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 42 hari beli (rejim ON 1, OFF 41); 36,141 posisi isian bina semula dan 193 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-15.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 111 |
| BELUM CUKUP | 118 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 121 hari beli langsung (ada 42) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 41). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-05 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 42); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `N53X36` Supertrend + ADX>25 → keluar | GAGAL | 201 / 118 | 28 (0/28) | -1.86 | -1.86 | -0.054 [-0.469, +0.361] | +2.63 | 26 | 1.65 | -4.07 | 0 | 29 | -7.18 vs -9.37 |
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 71 / 68 | 24 (1/23) | -1.06 | -1.29 | +0.262 [-0.516, +1.041] | +2.61 | 35 | 1.22 | -2.16 | 1 | 42 | -1.39 vs -9.61 |
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur  | BELUM CUKUP | 34 / 27 | 19 (0/19) | -2.76 | -2.90 | -0.323 [-0.828, +0.183] | +2.55 | 44 | 0.55 | -3.93 | 0 | 41 | -2.06 vs -9.20 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 95 / 67 | 29 (1/28) | -1.17 | -1.72 | +0.033 [-0.337, +0.403] | +2.55 | 27 | 1.84 | -2.48 | 6 | 42 | +4.32 vs -9.61 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 68 / 22 | 23 (0/23) | -2.64 | -2.83 | -0.054 [-0.479, +0.371] | +2.44 | 34 | 1.06 | -4.41 | 0 | 40 | -4.89 vs -8.99 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 84 / 18 | 9 (0/9) | -3.89 | -4.14 | -0.048 [-0.413, +0.317] | +2.07 | 24 | 1.04 | -5.51 | 0 | 41 | -7.89 vs -9.20 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 195 / 74 | 31 (1/30) | -3.24 | -3.45 | -0.037 [-0.365, +0.292] | +1.83 | 23 | 1.52 | -5.28 | 1 | 42 | -5.32 vs -9.61 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 334 / 168 | 38 (1/37) | -3.07 | -3.40 | -0.077 [-0.422, +0.269] | +1.71 | 28 | 1.25 | -4.75 | 4 | 42 | -0.10 vs -9.61 |
| `N25X36` Supertrend + EMA + ADX>23 →  | GAGAL | 218 / 126 | 28 (0/28) | -2.65 | -2.65 | -0.151 [-0.572, +0.270] | +1.62 | 27 | 1.14 | -4.16 | 0 | 29 | -0.97 vs -9.37 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 479 / 422 | 41 (1/40) | -1.31 | -1.46 | -0.073 [-0.430, +0.284] | +1.58 | 28 | 1.63 | -2.75 | 7 | 42 | -7.83 vs -9.61 |
| `N119X13` 3 tutup turun berturut → kel | GAGAL | 340 / 104 | 25 (0/25) | -3.72 | -3.72 | -0.395 [-0.947, +0.156] | +1.54 | 38 | 0.59 | -5.04 | 0 | 29 | -10.00 vs -9.37 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 421 / 174 | 38 (1/37) | -3.76 | -4.07 | -0.069 [-0.428, +0.290] | +1.53 | 26 | 1.14 | -5.40 | 0 | 42 | -5.74 vs -9.61 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 465 / 320 | 39 (1/38) | -2.19 | -2.33 | -0.034 [-0.400, +0.332] | +1.44 | 27 | 1.40 | -3.68 | 4 | 42 | -0.05 vs -9.61 |
| `M18` EMA9/21 Pullback | GAGAL | 722 / 679 | 42 (1/41) | -0.94 | -1.31 | -0.088 [-0.399, +0.224] | +1.34 | 22 | 2.16 | -1.94 | 167 | 42 | -10.00 vs -9.61 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 281 / 260 | 37 (1/36) | -1.39 | -1.80 | -0.015 [-0.398, +0.369] | +1.29 | 22 | 2.02 | -2.63 | 41 | 42 | +1.86 vs -9.61 |
| `N40X16` OBV tinggi baharu + MA50 → k | GAGAL | 204 / 111 | 29 (0/29) | -2.81 | -2.81 | -0.161 [-0.700, +0.378] | +1.25 | 29 | 0.79 | -3.82 | 0 | 29 | -5.71 vs -9.37 |
| `N24X36` Supertrend(10,3) + ADX>20 →  | GAGAL | 310 / 213 | 29 (0/29) | -2.58 | -2.58 | -0.213 [-0.728, +0.301] | +1.24 | 25 | 1.31 | -4.34 | 0 | 29 | -5.97 vs -9.37 |
| `N40X36` OBV tinggi baharu + MA50 → k | GAGAL | 163 / 73 | 29 (0/29) | -3.18 | -3.18 | -0.128 [-0.634, +0.378] | +1.21 | 20 | 1.41 | -4.71 | 0 | 29 | -8.78 vs -9.37 |
| `M134` First Kiss After Daylight (L | BELUM CUKUP | 104 / 68 | 32 (1/31) | -3.94 | -4.30 | -0.132 [-0.461, +0.197] | +1.19 | 12 | 2.41 | -5.84 | 3 | 42 | -7.12 vs -9.61 |
| `M127` Slingshot Bullish | BELUM CUKUP | 126 / 113 | 26 (1/25) | -2.68 | -3.22 | -0.223 [-0.595, +0.149] | +1.03 | 9 | 1.98 | -3.42 | 31 | 42 | -8.32 vs -9.61 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

