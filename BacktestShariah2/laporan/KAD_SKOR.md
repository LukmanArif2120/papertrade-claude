# Kad skor keputusan (satu jawapan)

Dijana 2026-12-29 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-23 dan ≥ 10 hari beli dalam setiap rejim (kini ON 2, OFF 48; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-13

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data.

Penyebut: **94,634 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 230 kaedah, 50 hari beli (rejim ON 2, OFF 48); 36,141 posisi isian bina semula dan 194 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-28.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 106 |
| BELUM CUKUP | 124 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 134 hari beli langsung (ada 50) **dan** ≥ 10 dalam rejim ON (ada 2) **dan** ≥ 10 dalam rejim OFF (ada 48). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-23 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 50); ~2027-04-13. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur  | BELUM CUKUP | 37 / 30 | 21 (0/21) | -1.59 | -1.72 | -0.194 [-0.676, +0.288] | +3.32 | 46 | 0.76 | -3.06 | 0 | 49 | +1.50 vs -4.88 |
| `N53X36` Supertrend + ADX>25 → keluar | GAGAL | 227 / 145 | 35 (1/34) | -0.71 | -0.71 | +0.027 [-0.304, +0.357] | +2.98 | 36 | 1.46 | -2.87 | 0 | 37 | -5.35 vs -4.45 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 111 / 79 | 34 (1/33) | -0.13 | -0.61 | +0.099 [-0.214, +0.411] | +2.85 | 30 | 2.28 | -1.85 | 6 | 50 | +7.69 vs -5.32 |
| `N201X36` MA20 silang MA50 atas MA50 x | GAGAL | 133 / 31 | 28 (1/27) | +0.76 | +0.76 | +0.075 [-0.491, +0.641] | +2.70 | 50 | 1.33 | -0.45 | 0 | 30 | +4.53 vs -4.27 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 75 / 28 | 27 (0/27) | -0.32 | -0.51 | +0.026 [-0.332, +0.384] | +2.40 | 47 | 1.07 | -2.03 | 0 | 48 | -1.59 vs -4.66 |
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 90 / 78 | 30 (2/28) | -0.73 | -0.92 | +0.226 [-0.431, +0.883] | +2.21 | 36 | 1.33 | -1.86 | 1 | 50 | -0.24 vs -5.32 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 88 / 20 | 10 (0/10) | -1.80 | -2.05 | +0.012 [-0.288, +0.312] | +2.08 | 42 | 0.84 | -3.32 | 0 | 49 | -4.79 vs -4.88 |
| `N119X13` 3 tutup turun berturut → kel | GAGAL | 370 / 122 | 32 (1/31) | -1.11 | -1.11 | -0.210 [-0.654, +0.234] | +2.06 | 47 | 0.81 | -2.42 | 0 | 37 | -4.57 vs -4.45 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 383 / 194 | 45 (2/43) | -1.24 | -1.54 | +0.004 [-0.285, +0.292] | +1.81 | 36 | 1.33 | -3.10 | 4 | 50 | +3.83 vs -5.32 |
| `N25X36` Supertrend + EMA + ADX>23 →  | GAGAL | 250 / 157 | 36 (1/35) | -1.17 | -1.17 | -0.029 [-0.385, +0.328] | +1.80 | 34 | 1.35 | -2.90 | 0 | 37 | +4.10 vs -4.45 |
| `N124X36` Episodic pivot gap 8-10% → k | BELUM CUKUP | 78 / 41 | 22 (0/22) | -0.12 | -0.12 | -0.056 [-0.499, +0.387] | +1.58 | 36 | 1.74 | -2.23 | 0 | 37 | -5.57 vs -4.45 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 598 / 475 | 49 (2/47) | -0.82 | -0.95 | -0.006 [-0.317, +0.304] | +1.56 | 32 | 1.56 | -2.26 | 7 | 50 | -5.49 vs -5.32 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 212 / 88 | 37 (2/35) | -0.95 | -1.18 | +0.040 [-0.230, +0.310] | +1.45 | 36 | 1.45 | -3.33 | 1 | 50 | -2.48 vs -5.32 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 478 / 211 | 45 (2/43) | -1.31 | -1.60 | +0.020 [-0.281, +0.321] | +1.37 | 40 | 1.10 | -3.07 | 0 | 50 | -2.95 vs -5.32 |
| `N40X36` OBV tinggi baharu + MA50 → k | GAGAL | 245 / 106 | 36 (1/35) | -0.98 | -0.98 | -0.018 [-0.416, +0.380] | +1.35 | 39 | 1.12 | -2.39 | 0 | 37 | -7.17 vs -4.45 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 515 / 372 | 47 (2/45) | -1.30 | -1.43 | +0.026 [-0.284, +0.336] | +1.34 | 33 | 1.40 | -2.90 | 4 | 50 | +5.81 vs -5.32 |
| `N45X36` Undur EMA21 cerun positif →  | GAGAL | 512 / 313 | 36 (1/35) | -0.98 | -0.98 | -0.097 [-0.561, +0.367] | +1.29 | 37 | 1.22 | -2.44 | 0 | 37 | -2.52 vs -4.45 |
| `N24X36` Supertrend(10,3) + ADX>20 →  | GAGAL | 382 / 275 | 37 (1/36) | -1.21 | -1.21 | -0.077 [-0.508, +0.354] | +1.28 | 33 | 1.37 | -3.09 | 0 | 37 | -2.87 vs -4.45 |
| `N66X36` 52w tinggi + pengesahan 1% → | GAGAL | 62 / 22 | 21 (0/21) | -1.19 | -1.19 | -0.066 [-0.522, +0.390] | +1.27 | 44 | 1.01 | -3.29 | 0 | 36 | -4.27 vs -4.60 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 319 / 281 | 44 (1/43) | -1.07 | -1.46 | +0.038 [-0.291, +0.367] | +1.26 | 24 | 1.99 | -2.34 | 43 | 50 | +6.74 vs -5.32 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

