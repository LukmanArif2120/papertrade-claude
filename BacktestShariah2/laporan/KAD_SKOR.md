# Kad skor keputusan (satu jawapan)

Dijana 2026-12-31 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-27 dan ≥ 10 hari beli dalam setiap rejim (kini ON 3, OFF 48; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-12-30 (1 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **96,423 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 230 kaedah, 51 hari beli (rejim ON 3, OFF 48); 36,141 posisi isian bina semula dan 194 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-29.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 110 |
| BELUM CUKUP | 120 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 136 hari beli langsung (ada 51) **dan** ≥ 10 dalam rejim ON (ada 3) **dan** ≥ 10 dalam rejim OFF (ada 48). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-27 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 52); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur  | BELUM CUKUP | 37 / 30 | 21 (0/21) | -1.54 | -1.67 | -0.185 [-0.658, +0.288] | +3.32 | 46 | 0.78 | -2.99 | 0 | 51 | +1.47 vs -5.10 |
| `N53X36` Supertrend + ADX>25 → keluar | GAGAL | 228 / 149 | 36 (2/34) | -0.48 | -0.48 | +0.041 [-0.281, +0.363] | +2.90 | 36 | 1.54 | -2.77 | 0 | 39 | -5.81 vs -4.71 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 111 / 79 | 34 (1/33) | -0.01 | -0.49 | +0.104 [-0.202, +0.410] | +2.85 | 30 | 2.36 | -1.75 | 6 | 52 | +9.03 vs -5.55 |
| `N201X36` MA20 silang MA50 atas MA50 x | GAGAL | 143 / 31 | 29 (2/27) | +0.92 | +0.92 | +0.082 [-0.465, +0.629] | +2.69 | 49 | 1.50 | -0.32 | 0 | 32 | +4.00 vs -4.57 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 75 / 29 | 27 (0/27) | -0.19 | -0.37 | +0.030 [-0.321, +0.380] | +2.40 | 47 | 1.10 | -1.91 | 0 | 50 | -2.58 vs -4.88 |
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 98 / 79 | 31 (3/28) | -0.83 | -1.00 | +0.207 [-0.438, +0.852] | +2.21 | 33 | 1.41 | -1.85 | 1 | 52 | -1.76 vs -5.55 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 88 / 20 | 10 (0/10) | -1.79 | -2.04 | +0.012 [-0.282, +0.306] | +2.08 | 40 | 0.94 | -3.38 | 0 | 51 | -4.04 vs -5.10 |
| `N119X13` 3 tutup turun berturut → kel | GAGAL | 372 / 125 | 33 (2/31) | -1.13 | -1.13 | -0.206 [-0.639, +0.228] | +2.04 | 47 | 0.80 | -2.44 | 0 | 39 | -4.15 vs -4.71 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 398 / 195 | 46 (3/43) | -1.09 | -1.38 | +0.008 [-0.276, +0.291] | +1.81 | 37 | 1.32 | -2.90 | 4 | 52 | +4.58 vs -5.55 |
| `N25X36` Supertrend + EMA + ADX>23 →  | GAGAL | 252 / 162 | 37 (2/35) | -0.91 | -0.91 | -0.011 [-0.359, +0.337] | +1.81 | 37 | 1.32 | -2.73 | 0 | 39 | +4.85 vs -4.71 |
| `N124X36` Episodic pivot gap 8-10% → k | BELUM CUKUP | 78 / 41 | 22 (0/22) | +0.18 | +0.18 | -0.040 [-0.470, +0.391] | +1.57 | 35 | 1.95 | -2.02 | 0 | 39 | -6.37 vs -4.71 |
| `M15` Break & Retest + Henti ATR | GAGAL | 610 / 484 | 50 (3/47) | -0.88 | -1.00 | -0.012 [-0.317, +0.293] | +1.50 | 32 | 1.54 | -2.33 | 8 | 52 | -4.90 vs -5.55 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 213 / 89 | 38 (3/35) | -0.88 | -1.11 | +0.042 [-0.223, +0.306] | +1.44 | 35 | 1.52 | -3.34 | 1 | 52 | -0.90 vs -5.55 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 505 / 211 | 46 (3/43) | -1.20 | -1.47 | +0.021 [-0.274, +0.317] | +1.37 | 39 | 1.17 | -2.95 | 0 | 52 | -3.07 vs -5.55 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 517 / 375 | 48 (3/45) | -1.25 | -1.38 | +0.028 [-0.276, +0.332] | +1.33 | 32 | 1.47 | -2.88 | 4 | 52 | +6.71 vs -5.55 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 324 / 282 | 45 (2/43) | -1.00 | -1.39 | +0.044 [-0.278, +0.366] | +1.26 | 24 | 2.05 | -2.33 | 43 | 52 | +6.86 vs -5.55 |
| `N45X36` Undur EMA21 cerun positif →  | GAGAL | 535 / 315 | 37 (2/35) | -0.94 | -0.94 | -0.094 [-0.546, +0.359] | +1.26 | 36 | 1.29 | -2.44 | 0 | 39 | -2.57 vs -4.71 |
| `N66X36` 52w tinggi + pengesahan 1% → | GAGAL | 62 / 22 | 21 (0/21) | -1.06 | -1.06 | -0.059 [-0.503, +0.385] | +1.26 | 45 | 0.98 | -3.27 | 0 | 38 | -5.36 vs -4.88 |
| `N40X36` OBV tinggi baharu + MA50 → k | GAGAL | 251 / 106 | 37 (2/35) | -0.86 | -0.86 | -0.013 [-0.401, +0.375] | +1.25 | 39 | 1.20 | -2.27 | 0 | 39 | -6.29 vs -4.71 |
| `N24X36` Supertrend(10,3) + ADX>20 →  | GAGAL | 387 / 284 | 38 (2/36) | -1.02 | -1.02 | -0.060 [-0.482, +0.362] | +1.23 | 34 | 1.41 | -2.98 | 0 | 39 | -2.84 vs -4.71 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

