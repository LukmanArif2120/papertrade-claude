# Kad skor keputusan (satu jawapan)

Dijana 2026-12-25 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-14 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 48; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data.

Penyebut: **92,358 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 49 hari beli (rejim ON 1, OFF 48); 36,141 posisi isian bina semula dan 194 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-24.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 104 |
| BELUM CUKUP | 125 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 128 hari beli langsung (ada 49) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 48). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-14 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 49); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur  | BELUM CUKUP | 37 / 29 | 21 (0/21) | -1.52 | -1.65 | -0.191 [-0.684, +0.302] | +3.55 | 43 | 0.87 | -2.98 | 0 | 48 | +1.80 vs -4.84 |
| `N53X36` Supertrend + ADX>25 → keluar | GAGAL | 219 / 145 | 34 (0/34) | -0.48 | -0.48 | +0.045 [-0.296, +0.386] | +3.06 | 36 | 1.57 | -2.74 | 0 | 36 | -3.58 vs -4.41 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 111 / 78 | 34 (1/33) | +0.05 | -0.43 | +0.112 [-0.209, +0.432] | +2.85 | 31 | 2.30 | -1.72 | 6 | 49 | +7.64 vs -5.29 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 75 / 27 | 27 (0/27) | -0.06 | -0.24 | +0.035 [-0.331, +0.401] | +2.61 | 47 | 1.13 | -1.83 | 0 | 47 | -1.01 vs -4.62 |
| `N201X36` MA20 silang MA50 atas MA50 x | GAGAL | 115 / 30 | 27 (0/27) | +1.11 | +1.11 | +0.086 [-0.501, +0.674] | +2.52 | 49 | 1.58 | -0.24 | 0 | 29 | +4.63 vs -4.22 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 88 / 20 | 10 (0/10) | -1.62 | -1.87 | +0.017 [-0.290, +0.325] | +2.18 | 45 | 0.77 | -3.20 | 0 | 48 | -4.73 vs -4.84 |
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 89 / 78 | 29 (1/28) | -0.68 | -0.86 | +0.239 [-0.432, +0.911] | +2.04 | 36 | 1.34 | -1.83 | 1 | 49 | +0.13 vs -5.29 |
| `N119X13` 3 tutup turun berturut → kel | GAGAL | 368 / 121 | 31 (0/31) | -1.04 | -1.04 | -0.213 [-0.669, +0.244] | +2.03 | 48 | 0.79 | -2.36 | 0 | 36 | -4.73 vs -4.41 |
| `N25X36` Supertrend + EMA + ADX>23 →  | GAGAL | 242 / 156 | 35 (0/35) | -0.91 | -0.91 | -0.009 [-0.378, +0.360] | +1.90 | 35 | 1.46 | -2.79 | 0 | 36 | +4.61 vs -4.41 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 370 / 194 | 44 (1/43) | -1.00 | -1.31 | +0.014 [-0.282, +0.311] | +1.74 | 38 | 1.31 | -2.91 | 4 | 49 | +3.74 vs -5.29 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 589 / 466 | 48 (1/47) | -0.74 | -0.86 | +0.004 [-0.313, +0.320] | +1.61 | 32 | 1.63 | -2.21 | 7 | 49 | -5.50 vs -5.29 |
| `N124X36` Episodic pivot gap 8-10% → k | BELUM CUKUP | 78 / 41 | 22 (0/22) | +0.18 | +0.18 | -0.042 [-0.497, +0.414] | +1.56 | 36 | 1.85 | -1.98 | 0 | 36 | -5.81 vs -4.41 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 210 / 88 | 36 (1/35) | -0.91 | -1.13 | +0.043 [-0.234, +0.319] | +1.46 | 37 | 1.42 | -3.32 | 1 | 49 | -2.08 vs -5.29 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 319 / 279 | 44 (1/43) | -1.03 | -1.41 | +0.044 [-0.291, +0.380] | +1.38 | 25 | 1.92 | -2.31 | 43 | 49 | +6.41 vs -5.29 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 462 / 211 | 44 (1/43) | -1.15 | -1.44 | +0.028 [-0.281, +0.336] | +1.37 | 40 | 1.14 | -3.00 | 0 | 49 | -3.42 vs -5.29 |
| `N24X36` Supertrend(10,3) + ADX>20 →  | GAGAL | 372 / 272 | 36 (0/36) | -1.03 | -1.03 | -0.060 [-0.507, +0.386] | +1.37 | 34 | 1.43 | -3.01 | 0 | 36 | -3.62 vs -4.41 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 503 / 372 | 46 (1/45) | -1.28 | -1.41 | +0.030 [-0.288, +0.347] | +1.36 | 32 | 1.46 | -2.92 | 4 | 49 | +6.63 vs -5.29 |
| `N66X36` 52w tinggi + pengesahan 1% → | GAGAL | 62 / 22 | 21 (0/21) | -1.07 | -1.07 | -0.063 [-0.533, +0.407] | +1.26 | 53 | 0.70 | -3.21 | 0 | 35 | -3.41 vs -4.56 |
| `N40X36` OBV tinggi baharu + MA50 → k | GAGAL | 242 / 103 | 35 (0/35) | -0.80 | -0.80 | -0.009 [-0.420, +0.402] | +1.23 | 40 | 1.13 | -2.23 | 0 | 36 | -6.65 vs -4.41 |
| `N45X36` Undur EMA21 cerun positif →  | GAGAL | 496 / 306 | 35 (0/35) | -0.85 | -0.85 | -0.089 [-0.569, +0.391] | +1.23 | 38 | 1.23 | -2.35 | 0 | 36 | -3.05 vs -4.41 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

