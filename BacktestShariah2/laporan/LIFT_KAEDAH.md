# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-25 10:55 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **73,927 saham-hari** dengan ufuk 10 sesi lengkap, 40 hari beli, 229 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 39.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **203** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | 33 | 18 | 8 | -0.02 | **+3.55** | +2.06 | 0.0788 | tidak | BELUM CUKUP |
| `N53X36` Supertrend + ADX>25 → keluar s | 197 | 26 | 6 | -0.38 | **+3.06** | +1.20 | 0.2836 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 94 | 29 | 9 | +1.04 | **+2.85** | +3.07 | 0.0153 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 67 | 22 | 7 | -0.36 | **+2.61** | +1.65 | 0.1494 | tidak | BELUM CUKUP |
| `N201X36`  | 61 | 19 | 5 | +0.95 | **+2.52** | +2.94 | 0.0426 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 80 | 8 | 8 | -1.66 | **+2.18** | +2.27 | 0.0572 | tidak | BELUM CUKUP |
| `M133` Bull Hook (Crabel) | 70 | 23 | 9 | -0.35 | **+2.04** | +1.29 | 0.2343 | tidak | BELUM CUKUP |
| `N119X13` 3 tutup turun berturut → kelua | 336 | 23 | 6 | -1.05 | **+2.03** | +3.40 | 0.0193 | tidak | BELUM CUKUP |
| `N25X36` Supertrend + EMA + ADX>23 → ke | 210 | 26 | 6 | -1.74 | **+1.90** | +1.03 | 0.3490 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 327 | 36 | 9 | +0.58 | **+1.74** | +2.61 | 0.0310 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 465 | 39 | 9 | +0.33 | **+1.61** | +2.00 | 0.0801 | tidak | BELUM CUKUP |
| `N124X36` Episodic pivot gap 8-10% → kel | 72 | 20 | 6 | -0.88 | **+1.56** | +1.00 | 0.3611 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 194 | 30 | 9 | -0.77 | **+1.46** | +1.98 | 0.0832 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 275 | 36 | 9 | -0.99 | **+1.38** | +2.66 | 0.0287 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 418 | 36 | 9 | -0.10 | **+1.37** | +2.28 | 0.0521 | tidak | BELUM CUKUP |
| `N24X36` Supertrend(10,3) + ADX>20 → ke | 293 | 27 | 6 | -1.89 | **+1.37** | +0.75 | 0.4846 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 456 | 37 | 9 | +0.06 | **+1.36** | +2.73 | 0.0257 | tidak | BELUM CUKUP |
| `N66X36` 52w tinggi + pengesahan 1% → k | 56 | 17 | 6 | -2.74 | **+1.26** | +0.75 | 0.4847 | tidak | BELUM CUKUP |
| `N45X36` Undur EMA21 cerun positif → ke | 351 | 26 | 6 | -1.09 | **+1.23** | +1.25 | 0.2682 | tidak | BELUM CUKUP |
| `N40X36` OBV tinggi baharu + MA50 → kel | 154 | 27 | 6 | -1.65 | **+1.23** | +1.12 | 0.3130 | tidak | BELUM CUKUP |
| `N202X36`  | 158 | 17 | 5 | +1.51 | **+1.21** | +1.18 | 0.3021 | tidak | BELUM CUKUP |
| `N53X17` Supertrend + ADX>25 → keluar b | 150 | 24 | 6 | -2.57 | **+1.20** | +1.01 | 0.3579 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 692 | 40 | 9 | -0.90 | **+1.09** | +1.70 | 0.1272 | tidak | BELUM CUKUP |
| `M08` SMA20 + SMA200 | 372 | 38 | 9 | -0.25 | **+1.01** | +1.96 | 0.0860 | tidak | BELUM CUKUP |
| `N40X16` OBV tinggi baharu + MA50 → kel | 191 | 27 | 6 | -1.91 | **+0.98** | +0.99 | 0.3688 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **128** (dikira semula setiap larian). Ada 40. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
