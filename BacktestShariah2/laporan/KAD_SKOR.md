# Kad skor keputusan (satu jawapan)

Dijana 2027-01-01 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-26 dan ≥ 10 hari beli dalam setiap rejim (kini ON 4, OFF 49; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-13

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-12-30 (2 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **99,227 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 230 kaedah, 53 hari beli (rejim ON 4, OFF 49); 36,141 posisi isian bina semula dan 194 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-31.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 117 |
| BELUM CUKUP | 113 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 135 hari beli langsung (ada 53) **dan** ≥ 10 dalam rejim ON (ada 4) **dan** ≥ 10 dalam rejim OFF (ada 49). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-26 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 53); ~2027-04-13. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur  | BELUM CUKUP | 37 / 30 | 21 (0/21) | -1.66 | -1.79 | -0.189 [-0.643, +0.265] | +3.32 | 46 | 0.76 | -3.03 | 0 | 52 | +1.25 vs -5.96 |
| `N203X36` Gap 2% lalu MA20 silang MA50 | GAGAL | 70 / 13 | 24 (3/21) | +0.27 | +0.27 | +0.140 [-0.469, +0.749] | +3.01 | 36 | 1.98 | -1.41 | 0 | 33 | +1.45 vs -5.70 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 117 / 83 | 36 (2/34) | -0.08 | -0.55 | +0.096 [-0.198, +0.391] | +2.85 | 29 | 2.39 | -1.79 | 6 | 53 | +8.49 vs -6.40 |
| `N53X36` Supertrend + ADX>25 → keluar | GAGAL | 237 / 151 | 38 (3/35) | -1.01 | -1.01 | +0.004 [-0.308, +0.316] | +2.72 | 32 | 1.57 | -3.16 | 0 | 40 | -6.77 vs -5.68 |
| `N201X36` MA20 silang MA50 atas MA50 x | GAGAL | 158 / 37 | 31 (3/28) | -0.47 | -0.47 | +0.029 [-0.493, +0.550] | +2.70 | 31 | 1.85 | -1.73 | 0 | 33 | +2.61 vs -5.70 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 75 / 33 | 27 (0/27) | -0.99 | -1.18 | +0.004 [-0.336, +0.344] | +2.33 | 39 | 1.30 | -2.68 | 0 | 51 | -3.25 vs -5.74 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 88 / 20 | 10 (0/10) | -2.74 | -2.99 | -0.012 [-0.296, +0.273] | +2.08 | 34 | 0.97 | -4.44 | 0 | 52 | -4.19 vs -5.96 |
| `N119X13` 3 tutup turun berturut → kel | GAGAL | 378 / 132 | 35 (3/32) | -2.18 | -2.18 | -0.237 [-0.650, +0.175] | +1.93 | 43 | 0.73 | -3.58 | 0 | 40 | -4.02 vs -5.68 |
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 98 / 87 | 31 (3/28) | -1.06 | -1.23 | +0.169 [-0.458, +0.795] | +1.86 | 30 | 1.47 | -2.09 | 1 | 53 | -2.35 vs -6.40 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 420 / 199 | 48 (4/44) | -1.78 | -2.05 | -0.018 [-0.294, +0.258] | +1.79 | 30 | 1.53 | -3.58 | 4 | 53 | +3.67 vs -6.40 |
| `N25X36` Supertrend + EMA + ADX>23 →  | GAGAL | 262 / 167 | 39 (3/36) | -1.57 | -1.57 | -0.055 [-0.393, +0.283] | +1.72 | 32 | 1.34 | -3.38 | 0 | 40 | +1.99 vs -5.68 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 216 / 91 | 40 (4/36) | -1.77 | -1.99 | +0.013 [-0.247, +0.272] | +1.48 | 29 | 1.66 | -4.33 | 1 | 53 | -1.16 vs -6.40 |
| `M15` Break & Retest + Henti ATR | GAGAL | 625 / 505 | 52 (4/48) | -1.11 | -1.23 | -0.033 [-0.331, +0.265] | +1.46 | 29 | 1.66 | -2.56 | 8 | 53 | -5.10 vs -6.40 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 526 / 388 | 50 (4/46) | -1.58 | -1.70 | +0.005 [-0.289, +0.299] | +1.35 | 28 | 1.65 | -3.19 | 4 | 53 | +5.53 vs -6.40 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 552 / 212 | 48 (4/44) | -1.95 | -2.20 | -0.005 [-0.292, +0.283] | +1.33 | 31 | 1.34 | -3.65 | 0 | 53 | -4.34 vs -6.40 |
| `N40X36` OBV tinggi baharu + MA50 → k | GAGAL | 262 / 118 | 39 (3/36) | -1.68 | -1.68 | -0.048 [-0.421, +0.325] | +1.31 | 28 | 1.49 | -3.15 | 0 | 40 | -6.74 vs -5.68 |
| `N45X36` Undur EMA21 cerun positif →  | GAGAL | 591 / 350 | 39 (3/36) | -1.55 | -1.55 | -0.128 [-0.561, +0.305] | +1.30 | 27 | 1.54 | -3.04 | 0 | 40 | -3.49 vs -5.68 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 329 / 294 | 46 (3/43) | -1.05 | -1.45 | +0.033 [-0.278, +0.343] | +1.21 | 23 | 2.21 | -2.38 | 44 | 53 | +6.03 vs -6.40 |
| `N124X36` Episodic pivot gap 8-10% → k | BELUM CUKUP | 78 / 41 | 22 (0/22) | -0.55 | -0.55 | -0.072 [-0.484, +0.339] | +1.19 | 31 | 2.03 | -2.80 | 0 | 40 | -6.94 vs -5.68 |
| `N66X36` 52w tinggi + pengesahan 1% → | GAGAL | 67 / 23 | 23 (1/22) | -1.36 | -1.36 | -0.069 [-0.490, +0.351] | +1.13 | 42 | 1.05 | -3.49 | 0 | 39 | -6.59 vs -5.95 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

