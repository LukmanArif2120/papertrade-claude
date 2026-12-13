# Kad skor keputusan (satu jawapan)

Dijana 2026-12-13 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-03-30 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 39; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (40 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **73,926 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 40 hari beli (rejim ON 1, OFF 39); 36,141 posisi isian bina semula dan 193 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-11.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 100 |
| BELUM CUKUP | 129 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 117 hari beli langsung (ada 40) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 39). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-03-30 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 40); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `N53X36` Supertrend + ADX>25 → keluar | GAGAL | 197 / 111 | 26 (0/26) | -0.66 | -0.66 | +0.041 [-0.392, +0.474] | +3.01 | 32 | 1.73 | -3.20 | 0 | 27 | -4.64 vs -9.08 |
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 70 / 67 | 23 (1/22) | -1.08 | -1.32 | +0.262 [-0.553, +1.076] | +2.95 | 33 | 1.35 | -2.26 | 1 | 40 | -1.40 vs -9.40 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 95 / 63 | 29 (1/28) | -0.27 | -0.82 | +0.097 [-0.244, +0.437] | +2.56 | 36 | 1.66 | -1.69 | 6 | 40 | +6.11 vs -9.40 |
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur  | BELUM CUKUP | 33 / 24 | 18 (0/18) | -2.39 | -2.53 | -0.298 [-0.826, +0.230] | +2.54 | 42 | 0.66 | -3.57 | 0 | 39 | -1.94 vs -8.91 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 67 / 21 | 22 (0/22) | -1.48 | -1.68 | -0.013 [-0.442, +0.415] | +2.44 | 46 | 0.79 | -2.87 | 0 | 38 | -2.29 vs -8.67 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 80 / 17 | 8 (0/8) | -1.94 | -2.19 | +0.015 [-0.329, +0.358] | +2.07 | 41 | 0.84 | -3.36 | 0 | 39 | -5.59 vs -8.91 |
| `N25X36` Supertrend + EMA + ADX>23 →  | GAGAL | 210 / 113 | 26 (0/26) | -1.67 | -1.67 | -0.079 [-0.509, +0.352] | +1.97 | 29 | 1.47 | -3.47 | 0 | 27 | +1.98 vs -9.08 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 193 / 54 | 30 (1/29) | -1.65 | -1.81 | +0.018 [-0.281, +0.316] | +1.82 | 32 | 1.37 | -3.50 | 1 | 40 | -4.15 vs -9.40 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 327 / 153 | 36 (1/35) | -1.78 | -2.09 | -0.020 [-0.341, +0.301] | +1.77 | 33 | 1.32 | -3.54 | 4 | 40 | +1.30 vs -9.40 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 465 / 403 | 39 (1/38) | -1.13 | -1.26 | -0.039 [-0.395, +0.317] | +1.56 | 28 | 1.72 | -2.65 | 6 | 40 | -6.44 vs -9.40 |
| `N24X36` Supertrend(10,3) + ADX>20 →  | GAGAL | 293 / 193 | 27 (0/27) | -1.83 | -1.83 | -0.140 [-0.687, +0.406] | +1.56 | 28 | 1.51 | -3.91 | 0 | 27 | -2.61 vs -9.08 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 418 / 152 | 36 (1/35) | -2.24 | -2.51 | -0.013 [-0.347, +0.322] | +1.54 | 31 | 1.30 | -3.85 | 0 | 40 | -3.76 vs -9.40 |
| `M18` EMA9/21 Pullback | GAGAL | 691 / 648 | 40 (1/39) | -0.84 | -1.21 | -0.057 [-0.365, +0.250] | +1.45 | 22 | 2.32 | -1.87 | 162 | 40 | -9.42 vs -9.40 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 456 / 291 | 37 (1/36) | -1.32 | -1.46 | +0.024 [-0.325, +0.373] | +1.39 | 31 | 1.53 | -2.86 | 4 | 40 | +2.35 vs -9.40 |
| `N40X16` OBV tinggi baharu + MA50 → k | BELUM CUKUP | 191 / 104 | 27 (0/27) | -2.17 | -2.17 | -0.113 [-0.667, +0.441] | +1.35 | 34 | 0.81 | -3.13 | 0 | 27 | -5.22 vs -9.08 |
| `M134` First Kiss After Daylight (L | BELUM CUKUP | 101 / 59 | 30 (1/29) | -3.22 | -3.54 | -0.082 [-0.403, +0.238] | +1.22 | 17 | 1.92 | -5.21 | 3 | 40 | -6.38 vs -9.40 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 274 / 247 | 36 (1/35) | -1.35 | -1.76 | +0.001 [-0.392, +0.395] | +1.19 | 23 | 1.94 | -2.54 | 41 | 40 | +0.89 vs -9.40 |
| `N40X36` OBV tinggi baharu + MA50 → k | BELUM CUKUP | 154 / 56 | 27 (0/27) | -1.89 | -1.89 | -0.051 [-0.562, +0.460] | +1.16 | 26 | 1.56 | -3.64 | 0 | 27 | -7.85 vs -9.08 |
| `M127` Slingshot Bullish | BELUM CUKUP | 126 / 111 | 26 (1/25) | -2.37 | -2.91 | -0.170 [-0.519, +0.180] | +0.99 | 12 | 2.01 | -3.21 | 31 | 40 | -8.10 vs -9.40 |
| `M118` Expansion Pivot (Cooper) | BELUM CUKUP | 126 / 78 | 30 (1/29) | -2.21 | -2.36 | -0.011 [-0.343, +0.321] | +0.88 | 29 | 1.31 | -3.73 | 1 | 40 | -0.43 vs -9.40 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

