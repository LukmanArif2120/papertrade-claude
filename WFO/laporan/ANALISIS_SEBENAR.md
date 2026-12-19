# Analisis prestasi sebenar Papertrade C lawan jangkaan backtest

Dijana oleh `WFO/kod/analisis_sebenar.py`. Sumber: semua `papertrade/claude*.csv` (47150 posisi sah; 29034 tutup, 18116 terbuka; 2026-10-08 hingga 2026-12-18). Jangkaan = registry set 431 bagi varian modul (dalam sampel bagi M115–M161).

Ujian hanya atas posisi MATANG (dibeli >= 1.5 x hari pegang jangkaan dan >= 14 hari lalu; tutup = untung akhir, terbuka = untung semasa) untuk elak bias pemilihan (yang tutup awal kebanyakannya kena henti). Ambang: >= 10 posisi matang. AMARAN = kadar menang (z) atau purata (t) < −2 berbanding jangkaan.

**Ringkasan:** 54 AMARAN, 114 SELARI, 62 data belum cukup.

| Kaedah | Status | n | Matang | Menang matang | Menang jangka | Purata matang % | Purata jangka % | Hari jangka | Tutup (awal) | Purata tutup % | Terbuka purata % | z | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M73 ADX(5) > 40 + Julat Terkecil 6 Hari | AMARAN | 474 | 384 | 60% | 63% | -0.46 | 0.18 | 5 | 408 | -0.04 | -2.40 | -1.3 | -2.0 |
| M14 Walking with the Whales | AMARAN | 470 | 264 | 8% | 21% | -1.32 | 1.52 | 15 | 400 | -2.21 | 8.35 | -5.3 | -5.8 |
| M92 CCI-50 | AMARAN | 465 | 298 | 40% | 49% | -1.53 | 1.17 | 13 | 384 | -2.22 | 3.70 | -2.9 | -6.0 |
| M159 Heikin-Ashi Trend | AMARAN | 436 | 347 | 33% | 40% | -0.94 | 0.17 | 6 | 377 | -1.29 | 1.82 | -2.6 | -2.4 |
| M13 Garis Trend Action/Safety Line | AMARAN | 452 | 296 | 29% | 34% | -1.36 | 0.97 | 11 | 373 | -2.37 | 3.94 | -1.8 | -4.1 |
| M20 EMA10/15 Crossover + Sudut | AMARAN | 415 | 338 | 29% | 39% | -1.06 | 0.22 | 7 | 373 | -1.33 | 0.61 | -3.7 | -3.7 |
| M03 BB Break + Divergence RSI | AMARAN | 448 | 341 | 56% | 56% | -0.64 | 0.58 | 8 | 370 | -0.89 | -0.33 | -0.1 | -2.9 |
| M116 2/20 EMA Breakout (Landry) | AMARAN | 394 | 272 | 40% | 50% | -1.88 | 0.40 | 9 | 333 | -2.09 | 0.14 | -3.2 | -5.2 |
| M102 Stockbee SLTB | AMARAN | 406 | 231 | 13% | 18% | -1.79 | 1.34 | 16 | 331 | -3.28 | 7.14 | -2.2 | -6.2 |
| M15 Break & Retest + Henti ATR | AMARAN | 391 | 261 | 33% | 33% | -0.52 | 1.08 | 12 | 329 | -1.70 | 7.88 | -0.2 | -3.1 |
| M70 Pecahan Hari Dalam | AMARAN | 360 | 262 | 10% | 11% | -0.39 | 0.84 | 10 | 323 | -1.69 | 9.77 | -1.0 | -3.0 |
| M161 EMA 10/21 + Supertrend (10,3) | AMARAN | 414 | 164 | 27% | 35% | -3.05 | 1.43 | 18 | 314 | -5.05 | 6.65 | -2.0 | -4.8 |
| M12 Parabolic SAR | AMARAN | 381 | 131 | 21% | 29% | -1.89 | 2.04 | 23 | 290 | -5.27 | 8.08 | -2.0 | -3.3 |
| M08 SMA20 + SMA200 | AMARAN | 328 | 215 | 22% | 32% | -1.28 | 1.07 | 12 | 289 | -2.05 | 7.41 | -2.9 | -3.7 |
| M155 Market Cycle Strategy | AMARAN | 429 | 187 | 28% | 49% | -4.47 | 1.56 | 17 | 282 | -6.38 | 3.36 | -5.7 | -6.1 |
| M19 Sneaky Pivot (proksi harian) | AMARAN | 342 | 240 | 30% | 44% | -2.20 | 0.27 | 11 | 278 | -2.81 | 1.84 | -4.2 | -3.9 |
| M66 IBD Undur Pertama ke Purata 50 Hari | AMARAN | 341 | 161 | 24% | 28% | -2.28 | 1.71 | 19 | 265 | -3.99 | 5.85 | -1.1 | -6.8 |
| M124 'Last' Stochastic Technique (ChartSchool) | AMARAN | 335 | 141 | 32% | 36% | -1.87 | 1.74 | 20 | 260 | -5.26 | 8.70 | -1.0 | -3.6 |
| M156 Single Penetration (DiNapoli) | AMARAN | 320 | 226 | 42% | 52% | -0.85 | 0.69 | 9 | 259 | -1.59 | 0.96 | -2.8 | -2.4 |
| M55 Guppy GMMA | AMARAN | 338 | 44 | 11% | 26% | -3.04 | 2.71 | 28 | 252 | -5.37 | 6.52 | -2.2 | -4.9 |
| M36 Turtle 55/20 | AMARAN | 324 | 45 | 20% | 32% | -3.64 | 2.65 | 30 | 235 | -6.41 | 6.32 | -1.7 | -6.5 |
| M153 Range Leader | AMARAN | 268 | 216 | 36% | 43% | -1.98 | 0.18 | 6 | 232 | -2.08 | 1.13 | -2.2 | -4.0 |
| M111 Sistem Volatiliti Wilder | AMARAN | 331 | 51 | 45% | 39% | -0.10 | 2.39 | 30 | 229 | -6.67 | 4.46 | 1.0 | -2.3 |
| M148 Natural Number Method | AMARAN | 244 | 185 | 21% | 35% | -2.63 | 0.50 | 10 | 226 | -2.84 | 2.35 | -4.0 | -6.8 |
| M123 CCI Correction (Lambert, ChartSchool) | AMARAN | 226 | 181 | 20% | 28% | -1.78 | 0.92 | 10 | 218 | -2.14 | 10.33 | -2.2 | -8.2 |
| M99 Three Line Break | AMARAN | 271 | 163 | 26% | 40% | -2.38 | 1.17 | 16 | 216 | -4.04 | 6.70 | -3.6 | -3.7 |
| M89 Chande 65sma-3cc | AMARAN | 260 | 83 | 29% | 34% | -1.14 | 1.83 | 26 | 209 | -5.60 | 7.04 | -1.0 | -2.7 |
| M31 Band Walk (BB 20/2) | AMARAN | 305 | 14 | 7% | 43% | -12.24 | 3.30 | 32 | 207 | -6.61 | 6.24 | -2.7 | -4.9 |
| M106 DMI Wilder | AMARAN | 227 | 139 | 27% | 32% | -1.21 | 1.01 | 12 | 202 | -2.58 | 6.90 | -1.2 | -2.8 |
| M158 Doubly Adaptive Profit Targets | AMARAN | 304 | 10 | 20% | 34% | -4.97 | 2.94 | 30 | 201 | -5.89 | 3.54 | -1.0 | -4.6 |
| M57 Landry Trend Knockout (TKO) | AMARAN | 249 | 141 | 15% | 21% | -2.56 | 1.55 | 18 | 198 | -4.28 | 7.99 | -1.8 | -5.8 |
| M02 MACD + SMA200 | AMARAN | 251 | 149 | 25% | 44% | -3.83 | 0.66 | 14 | 195 | -4.34 | -0.24 | -4.6 | -4.2 |
| M128 Inventory Retracement Bar (IRB, Rob Hoffman) | AMARAN | 227 | 136 | 27% | 34% | -1.91 | 0.55 | 12 | 191 | -2.53 | 5.41 | -1.6 | -4.2 |
| M160 Measured Move Up | AMARAN | 187 | 144 | 32% | 32% | -1.23 | 0.44 | 8 | 158 | -1.74 | 3.17 | -0.1 | -3.5 |
| M11 NR7 Breakout + Volume | AMARAN | 186 | 92 | 37% | 36% | -2.06 | 2.86 | 20 | 150 | -2.19 | 5.30 | 0.2 | -6.2 |
| M28 VWAP Separator + Kiss Pivot | AMARAN | 165 | 147 | 29% | 43% | -0.87 | 0.22 | 5 | 149 | -0.90 | 0.25 | -3.3 | -2.0 |
| M122 Moving Momentum (ChartSchool) | AMARAN | 197 | 53 | 13% | 35% | -4.62 | 1.79 | 24 | 142 | -7.92 | 5.05 | -3.3 | -4.9 |
| M90 Pring KST | AMARAN | 186 | 56 | 16% | 30% | -3.10 | 1.95 | 26 | 141 | -5.94 | 6.19 | -2.2 | -4.1 |
| M119 180 Bullish (Cooper) | AMARAN | 204 | 107 | 17% | 27% | -2.99 | 1.17 | 18 | 140 | -4.87 | 4.41 | -2.4 | -5.9 |
| M74 Lulus Baharu Trend Template Minervini | AMARAN | 163 | 87 | 21% | 24% | -0.53 | 2.72 | 20 | 138 | -3.51 | 8.88 | -0.7 | -3.2 |
| M95 Nisbah Kebaharuan High 52 Minggu (Bhootra & Hur) | AMARAN | 166 | 37 | 8% | 32% | -5.36 | 2.68 | 29 | 125 | -6.09 | 6.66 | -3.1 | -10.5 |
| M150 Trend Bar Failure (Brooks) | AMARAN | 140 | 90 | 27% | 37% | -1.38 | 0.54 | 13 | 119 | -2.26 | 2.43 | -2.0 | -3.0 |
| M76 Undercut & Rally pada Low Penting | AMARAN | 128 | 101 | 27% | 37% | -2.31 | 0.67 | 9 | 108 | -2.53 | 1.10 | -2.1 | -5.5 |
| M139 均线首次粘合向上发散 (MA berhimpun kali pertama, berkipas naik) | AMARAN | 168 | 62 | 34% | 51% | -4.21 | 1.31 | 19 | 100 | -5.18 | -1.26 | -2.7 | -3.7 |
| M154 HOLP (High of Low Period) | AMARAN | 170 | 23 | 17% | 39% | -4.07 | 1.93 | 27 | 91 | -9.77 | 3.61 | -2.1 | -2.0 |
| M127 Slingshot Bullish | AMARAN | 97 | 82 | 13% | 19% | -2.10 | 2.60 | 16 | 87 | -3.22 | 6.14 | -1.3 | -8.8 |
| M06 Minervini VCP Breakout | AMARAN | 119 | 13 | 8% | 33% | -5.06 | 2.49 | 29 | 85 | -7.33 | 6.24 | -1.9 | -7.2 |
| M50 Elder Triple Screen | AMARAN | 101 | 68 | 16% | 23% | -3.05 | 1.80 | 18 | 85 | -4.43 | 9.92 | -1.3 | -5.5 |
| M77 Undercut & Rally pada Purata Bergerak (MAU&R) | AMARAN | 106 | 60 | 18% | 25% | -1.81 | 2.69 | 15 | 78 | -2.88 | 5.89 | -1.1 | -5.4 |
| M32 Momentum Burst | AMARAN | 110 | 37 | 16% | 25% | -1.87 | 3.57 | 22 | 77 | -5.53 | 6.14 | -1.2 | -2.3 |
| M47 Holy Grail Raschke | AMARAN | 79 | 69 | 41% | 51% | -1.65 | 0.25 | 5 | 73 | -1.71 | 0.53 | -1.8 | -2.3 |
| M115 Bow Tie (Landry) | AMARAN | 38 | 34 | 12% | 27% | -3.40 | 1.06 | 18 | 35 | -4.52 | 9.78 | -2.0 | -4.0 |
| M46 Jurang Naik Boleh Beli (Buyable Gap Up) | AMARAN | 41 | 15 | 27% | 23% | -0.44 | 2.81 | 22 | 32 | -4.34 | 12.77 | 0.4 | -2.2 |
| M21 Marius 3 Persediaan (Pecahan+Jurang+Kesinambungan) | AMARAN | 17 | 11 | 27% | 26% | -1.35 | 2.57 | 8 | 13 | -2.33 | 2.70 | 0.1 | -3.3 |
| M49 Ichimoku (Tutup Atas Awan + Tenkan Silang Kijun) | DATA BELUM CUKUP | 370 | 0 |  | 23% |  | 3.99 | 34 | 277 | -5.05 | 5.93 |  |  |
| M105 Supertrend tulen | DATA BELUM CUKUP | 366 | 5 | 60% | 39% | 12.89 | 2.44 | 32 | 231 | -6.77 | 5.25 |  |  |
| M136 Short/Intermediate-term Low (Larry Williams) | DATA BELUM CUKUP | 394 | 0 |  | 24% |  | 112.90 | 343 | 213 | -10.25 | 3.60 |  |  |
| M125 2-Bar Breakout | DATA BELUM CUKUP | 418 | 0 |  | 30% |  | 166.86 | 443 | 210 | -9.99 | 5.17 |  |  |
| M82 Arthur Hill Rotasi Sasaran 10% | DATA BELUM CUKUP | 482 | 0 |  | 61% |  | 1.84 | 38 | 208 | -2.01 | -3.57 |  |  |
| M54 IBD Power Trend | DATA BELUM CUKUP | 247 | 0 |  | 30% |  | 3.37 | 37 | 173 | -6.56 | 6.23 |  |  |
| M80 Radge Saluran Purata Bergerak (MAC) | DATA BELUM CUKUP | 324 | 0 |  | 36% |  | 8.91 | 66 | 167 | -9.40 | 5.28 |  |  |
| M93 Bollinger Kaedah II: %b + MFI | DATA BELUM CUKUP | 294 | 0 |  | 36% |  | 8.20 | 62 | 163 | -7.37 | 5.23 |  |  |
| M79 Radge: 20% Flipper | DATA BELUM CUKUP | 320 | 0 |  | 40% |  | 6.25 | 60 | 160 | -10.32 | 3.34 |  |  |
| M10 EMA3 + CCI + MACD | DATA BELUM CUKUP | 201 | 0 |  | 33% |  | 4.70 | 54 | 143 | -7.39 | 10.46 |  |  |
| M81 Bensdorp Long Trend High Momentum | DATA BELUM CUKUP | 175 | 0 |  | 32% |  | 8.56 | 105 | 143 | -12.12 | 7.21 |  |  |
| M33 Supertrend + SMA10 | DATA BELUM CUKUP | 208 | 0 |  | 40% |  | 1.65 | 33 | 137 | -7.45 | 3.13 |  |  |
| M131 Ross Hook (Joe Ross) | DATA BELUM CUKUP | 221 | 0 |  | 30% |  | 2.35 | 30 | 131 | -6.75 | 5.60 |  |  |
| M137 Livermore System | DATA BELUM CUKUP | 200 | 0 |  | 35% |  | 4.22 | 37 | 127 | -7.12 | 5.20 |  |  |
| M30 BB Free Bar + Himpitan 50/2.5 | DATA BELUM CUKUP | 156 | 0 |  | 37% |  | 3.80 | 34 | 113 | -7.26 | 8.93 |  |  |
| M145 Yum-Yum Continuation | DATA BELUM CUKUP | 246 | 0 |  | 25% |  | 80.48 | 356 | 103 | -13.01 | 2.57 |  |  |
| M88 O'Neil Shakeout +3 | DATA BELUM CUKUP | 158 | 0 |  | 32% |  | 5.56 | 32 | 103 | -7.67 | 8.46 |  |  |
| M26 Garis Trend Undur 3 Sentuhan + Pecahan | DATA BELUM CUKUP | 127 | 0 |  | 50% |  | 5.17 | 39 | 95 | -2.04 | 0.75 |  |  |
| M39 Radge Pecahan Bollinger 100 hari | DATA BELUM CUKUP | 253 | 0 |  | 37% |  | 9.11 | 96 | 95 | -15.45 | 2.34 |  |  |
| M04 BB Squeeze Breakout | DATA BELUM CUKUP | 144 | 0 |  | 36% |  | 4.96 | 32 | 93 | -8.07 | 9.22 |  |  |
| M149 3-Step Pullback | DATA BELUM CUKUP | 211 | 0 |  | 19% |  | 59.37 | 273 | 93 | -8.11 | 3.16 |  |  |
| M134 First Kiss After Daylight (Landry) | DATA BELUM CUKUP | 103 | 0 |  | 34% |  | 5.41 | 35 | 68 | -6.77 | 7.50 |  |  |
| M48 Cooper 1-2-3-4 | DATA BELUM CUKUP | 102 | 3 | 67% | 34% | 1.40 | 2.79 | 30 | 64 | -6.73 | 7.26 |  |  |
| M29 EMA3 + RSI75 + Stokastik | DATA BELUM CUKUP | 84 | 0 |  | 18% |  | 3.22 | 35 | 63 | -3.76 | 3.31 |  |  |
| M117 Landry Pullback (high 2 bulan) | DATA BELUM CUKUP | 146 | 0 |  | 21% |  | 45.52 | 287 | 60 | -9.95 | 4.83 |  |  |
| M147 Improved Three-Bar Pullback | DATA BELUM CUKUP | 145 | 0 |  | 31% |  | 91.01 | 442 | 58 | -14.80 | 0.07 |  |  |
| M09 Volumatic VIDYA Pivot Retest | DATA BELUM CUKUP | 70 | 1 | 100% | 23% | 12.40 | 1.85 | 30 | 55 | -7.02 | 1.74 |  |  |
| M101 Bulkowski: Tiga lembah menaik | DATA BELUM CUKUP | 61 | 0 |  | 35% |  | 3.46 | 33 | 42 | -8.42 | 9.49 |  |  |
| M68 Kell Base n' Break | DATA BELUM CUKUP | 73 | 0 |  | 36% |  | 1.35 | 35 | 42 | -8.83 | 2.81 |  |  |
| M140 猎豹出击 (Serangan Cheetah) | DATA BELUM CUKUP | 73 | 6 | 17% | 36% | -2.93 | 5.31 | 25 | 40 | -7.88 | 7.33 |  |  |
| M05 MACD Divergence + Pengesahan | DATA BELUM CUKUP | 54 | 0 |  | 35% |  | 10.85 | 108 | 32 | -10.44 | 1.70 |  |  |
| M152 Spike & Ledge | DATA BELUM CUKUP | 89 | 0 |  | 52% |  | 3.20 | 36 | 32 | -11.57 | -1.53 |  |  |
| M59 Anjakan Julat RSI | DATA BELUM CUKUP | 54 | 0 |  | 34% |  | 3.10 | 37 | 32 | -10.19 | 3.79 |  |  |
| M107 Golden Cross SMA50/200 | DATA BELUM CUKUP | 59 | 0 |  | 32% |  | 15.43 | 110 | 30 | -11.01 | -1.18 |  |  |
| M142 Pecahan volum dari dasar (底部放量) | DATA BELUM CUKUP | 63 | 0 |  | 41% |  | 6.85 | 44 | 26 | -10.68 | 6.59 |  |  |
| M141 First Thrust (Landry) | DATA BELUM CUKUP | 40 | 0 |  | 39% |  | 4.05 | 37 | 25 | -12.48 | 5.91 |  |  |
| M78 Alvarez Pecahan Mingguan DTAYS | DATA BELUM CUKUP | 33 | 0 |  | 32% |  | 3.17 | 40 | 25 | -9.03 | 7.87 |  |  |
| M129 Wick Play | DATA BELUM CUKUP | 38 | 0 |  | 38% |  | 2.60 | 38 | 20 | -11.35 | 5.74 |  |  |
| M126 Hidden Smash Day (beli, Larry Williams) | DATA BELUM CUKUP | 27 | 0 |  | 35% |  | 5.15 | 33 | 19 | -7.40 | 4.60 |  |  |
| M120 Reversal New Highs | DATA BELUM CUKUP | 20 | 5 | 20% | 27% | 0.01 | 1.15 | 28 | 17 | -4.82 | 10.82 |  |  |
| M44 Tapak Rata IBD | DATA BELUM CUKUP | 16 | 5 | 40% | 30% | -3.69 | 0.39 | 28 | 14 | -5.79 | 4.69 |  |  |
| M84 Jarak purata bergerak MAD 21/200 | DATA BELUM CUKUP | 25 | 0 |  | 37% |  | 3.71 | 26 | 14 | -7.98 | 9.48 |  |  |
| M144 Screw Bar | DATA BELUM CUKUP | 24 | 2 | 50% | 41% | 1.40 | 7.68 | 23 | 13 | -3.33 | 4.03 |  |  |
| M87 IBD Tapak Menaik | DATA BELUM CUKUP | 16 | 2 | 50% | 32% | -6.33 | 3.49 | 30 | 12 | -8.19 | 11.47 |  |  |
| M135 3rd Watch | DATA BELUM CUKUP | 17 | 0 |  | 39% |  | 2.05 | 35 | 9 | -18.33 | 4.27 |  |  |
| M52 Radge Weekend Trend Trader | DATA BELUM CUKUP | 9 | 0 |  | 37% |  | 5.19 | 37 | 9 | -13.59 |  |  |  |
| M41 FW Penyatuan Mingguan | DATA BELUM CUKUP | 31 | 0 |  | 36% |  | 15.03 | 117 | 8 | -13.37 | -0.80 |  |  |
| M130 多方炮 (dua lilin hijau mengapit satu merah) | DATA BELUM CUKUP | 19 | 0 |  | 25% |  | 92.22 | 261 | 7 | -13.96 | 2.22 |  |  |
| M157 Consolidation Pivot Breakout (versi angka) | DATA BELUM CUKUP | 10 | 0 |  | 14% |  | 32.05 | 179 | 6 | -7.22 | 1.56 |  |  |
| M96 Momo India: Ranking Sharpe 3/6/12 bulan | DATA BELUM CUKUP | 13 | 0 |  | 43% |  | 12.18 | 54 | 6 | -13.20 | 3.69 |  |  |
| M38 Darvas Kotak | DATA BELUM CUKUP | 32 | 0 |  | 49% |  | 18.79 | 210 | 5 | -18.96 | -2.51 |  |  |
| M121 High 2 bull flag (Brooks) | DATA BELUM CUKUP | 14 | 0 |  | 47% |  | 2.47 | 49 | 4 | -16.77 | 2.82 |  |  |
| M37 Weinstein Peringkat 2 | DATA BELUM CUKUP | 8 | 0 |  | 41% |  | 5.49 | 42 | 4 | -6.78 | 1.18 |  |  |
| M45 High 52 Minggu (George & Hwang) | DATA BELUM CUKUP | 12 | 0 |  | 32% |  | 12.81 | 61 | 4 | -9.63 | 4.38 |  |  |
| M64 O'Neil Tiga Minggu Ketat | DATA BELUM CUKUP | 5 | 3 | 33% | 34% | 3.00 | 1.68 | 31 | 3 | -5.14 | 9.87 |  |  |
| M07 Qullamaggie Breakout | DATA BELUM CUKUP | 2 | 2 | 0% | 20% | -3.04 | 1.05 | 8 | 2 | -3.04 |  |  |  |
| M138 直升机空中加油 (Helikopter isi minyak di udara) | DATA BELUM CUKUP | 5 | 0 |  | 45% |  | 4.60 | 46 | 1 | -9.77 | -0.02 |  |  |
| M51 O'Neil Cawan & Pemegang | DATA BELUM CUKUP | 4 | 0 |  | 39% |  | 3.12 | 35 | 1 | -7.27 | 5.14 |  |  |
| M56 Gray & Vogel Momentum Lancar (FIP) | DATA BELUM CUKUP | 4 | 0 |  | 43% |  | 19.93 | 72 | 1 | -20.00 | 10.69 |  |  |
| M104 High Tight Flag / Power Play | DATA BELUM CUKUP | 2 | 0 |  | 35% |  | 5.62 | 33 | 0 |  | 24.85 |  |  |
| M24 Rotasi Momentum ROC12 + SMA200 | DATA BELUM CUKUP | 1 | 0 |  | 54% |  | 28.88 | 65 | 0 |  | 19.67 |  |  |
| M94 Pecutan Momentum (Chen, Yu & Wang) | DATA BELUM CUKUP | 23 | 0 |  | 63% |  | 24.04 | 121 | 0 |  | -1.05 |  |  |
| M18 EMA9/21 Pullback | SELARI | 415 | 320 | 24% | 26% | -0.23 | 0.40 | 7 | 372 | -1.16 | 8.89 | -0.5 | -1.5 |
| M35 Pocket Pivot Morales & Kacher | SELARI | 351 | 261 | 27% | 28% | 0.06 | 0.29 | 9 | 317 | -0.69 | 3.47 | -0.5 | -0.5 |
| N74X16  | SELARI | 330 | 190 | 44% |  | -0.59 |  |  | 292 | -1.54 | 9.16 |  |  |
| N28X16  | SELARI | 350 | 202 | 32% |  | -1.33 |  |  | 291 | -2.06 | 4.87 |  |  |
| N28X36  | SELARI | 356 | 207 | 35% |  | -1.91 |  |  | 291 | -2.12 | 3.29 |  |  |
| N08X36  | SELARI | 365 | 211 | 26% |  | -1.79 |  |  | 275 | -3.55 | 6.14 |  |  |
| N08X16  | SELARI | 368 | 213 | 32% |  | -0.90 |  |  | 271 | -2.90 | 6.21 |  |  |
| N113X36  | SELARI | 313 | 174 | 37% |  | -0.62 |  |  | 242 | -2.46 | 5.12 |  |  |
| N76X16  | SELARI | 330 | 190 | 36% |  | -1.13 |  |  | 242 | -2.50 | 4.59 |  |  |
| N113X16  | SELARI | 313 | 174 | 40% |  | -0.83 |  |  | 240 | -2.18 | 3.93 |  |  |
| N41X16  | SELARI | 354 | 206 | 32% |  | -1.64 |  |  | 239 | -3.17 | 4.79 |  |  |
| N56X16  | SELARI | 346 | 203 | 33% |  | -1.20 |  |  | 237 | -3.70 | 5.40 |  |  |
| N29X16  | SELARI | 349 | 200 | 32% |  | -2.48 |  |  | 234 | -4.17 | 4.28 |  |  |
| M25 VWAP Wave (proksi harian) | SELARI | 252 | 184 | 26% | 30% | -0.14 | 0.42 | 10 | 232 | -0.93 | 4.85 | -1.1 | -0.9 |
| N41X36  | SELARI | 351 | 207 | 24% |  | -1.95 |  |  | 228 | -4.21 | 5.34 |  |  |
| N56X36  | SELARI | 344 | 203 | 28% |  | -2.46 |  |  | 221 | -4.77 | 4.57 |  |  |
| N45X16  | SELARI | 335 | 193 | 36% |  | -0.81 |  |  | 220 | -3.48 | 5.19 |  |  |
| N76X36  | SELARI | 330 | 190 | 22% |  | -2.13 |  |  | 213 | -5.36 | 5.38 |  |  |
| N24X36  | SELARI | 340 | 200 | 28% |  | -2.20 |  |  | 212 | -4.92 | 4.37 |  |  |
| N29X36  | SELARI | 346 | 200 | 22% |  | -2.70 |  |  | 206 | -6.67 | 5.52 |  |  |
| N54X36  | SELARI | 340 | 198 | 23% |  | -3.14 |  |  | 205 | -6.44 | 5.71 |  |  |
| N48X36  | SELARI | 272 | 154 | 47% |  | -0.05 |  |  | 199 | -2.28 | 3.12 |  |  |
| N27X16  | SELARI | 329 | 190 | 29% |  | -1.88 |  |  | 196 | -3.72 | 2.60 |  |  |
| N45X36  | SELARI | 333 | 192 | 32% |  | -2.03 |  |  | 193 | -5.92 | 5.46 |  |  |
| N42X36  | SELARI | 273 | 165 | 41% |  | -1.95 |  |  | 192 | -3.19 | 4.63 |  |  |
| N09X36  | SELARI | 303 | 175 | 23% |  | -2.62 |  |  | 191 | -5.45 | 4.31 |  |  |
| N36X16  | SELARI | 319 | 188 | 33% |  | -1.81 |  |  | 191 | -4.50 | 3.64 |  |  |
| N36X36  | SELARI | 319 | 187 | 29% |  | -2.14 |  |  | 189 | -4.80 | 3.86 |  |  |
| N43X36  | SELARI | 304 | 178 | 23% |  | -2.68 |  |  | 187 | -6.03 | 4.19 |  |  |
| N42X16  | SELARI | 276 | 168 | 43% |  | -1.67 |  |  | 186 | -3.25 | 4.26 |  |  |
| N75X17  | SELARI | 329 | 189 | 39% |  | -2.01 |  |  | 182 | 1.29 | -4.84 |  |  |
| N47X16  | SELARI | 312 | 175 | 26% |  | -2.69 |  |  | 177 | -5.76 | 4.05 |  |  |
| N56X17  | SELARI | 344 | 202 | 34% |  | -2.44 |  |  | 168 | -2.36 | -0.01 |  |  |
| N53X36  | SELARI | 292 | 198 | 27% |  | -3.06 |  |  | 167 | -5.99 | 3.15 |  |  |
| N25X36  | SELARI | 296 | 193 | 27% |  | -2.89 |  |  | 166 | -6.34 | 3.49 |  |  |
| N27X36  | SELARI | 330 | 190 | 27% |  | -2.31 |  |  | 163 | -6.52 | 3.57 |  |  |
| N24X16  | SELARI | 328 | 200 | 26% |  | -1.71 |  |  | 162 | -7.02 | 4.03 |  |  |
| N54X16  | SELARI | 351 | 199 | 25% |  | -2.09 |  |  | 159 | -7.99 | 3.89 |  |  |
| N47X36  | SELARI | 310 | 175 | 25% |  | -2.89 |  |  | 157 | -7.26 | 3.46 |  |  |
| N07X16  | SELARI | 250 | 149 | 33% |  | -3.12 |  |  | 152 | -6.60 | 3.98 |  |  |
| N07X36  | SELARI | 248 | 148 | 28% |  | -2.83 |  |  | 148 | -7.22 | 4.48 |  |  |
| N24X17  | SELARI | 336 | 200 | 34% |  | -2.68 |  |  | 148 | -2.85 | -0.74 |  |  |
| N28X14  | SELARI | 342 | 202 | 36% |  | -2.69 |  |  | 148 | 0.64 | -3.27 |  |  |
| N53X16  | SELARI | 271 | 198 | 25% |  | -2.44 |  |  | 147 | -7.10 | 4.30 |  |  |
| N25X16  | SELARI | 279 | 193 | 28% |  | -2.07 |  |  | 144 | -7.19 | 4.30 |  |  |
| N36X14  | SELARI | 320 | 187 | 30% |  | -2.71 |  |  | 142 | -2.16 | -1.09 |  |  |
| N42X17  | SELARI | 273 | 167 | 44% |  | -1.04 |  |  | 137 | 0.11 | -1.08 |  |  |
| N68X16  | SELARI | 234 | 130 | 37% |  | -1.22 |  |  | 137 | -5.12 | 4.02 |  |  |
| N40X16  | SELARI | 240 | 136 | 39% |  | -0.88 |  |  | 133 | -3.92 | 3.28 |  |  |
| M151 Outside Bar Failure | SELARI | 182 | 34 | 29% | 27% | 1.83 | 1.93 | 26 | 132 | -4.42 | 6.21 | 0.4 | -0.0 |
| N75X14  | SELARI | 329 | 189 | 53% |  | -1.05 |  |  | 132 | 5.70 | -5.40 |  |  |
| N68X36  | SELARI | 230 | 130 | 35% |  | -1.64 |  |  | 131 | -6.06 | 3.75 |  |  |
| M34 Carter TTM Squeeze | SELARI | 170 | 23 | 39% | 34% | 1.25 | 2.38 | 30 | 125 | -4.94 | 7.71 | 0.5 | -0.7 |
| N42X14  | SELARI | 265 | 163 | 45% |  | -0.92 |  |  | 118 | 1.89 | -1.43 |  |  |
| N22X36  | SELARI | 243 | 135 | 24% |  | -3.41 |  |  | 116 | -8.13 | 3.66 |  |  |
| N22X16  | SELARI | 245 | 135 | 29% |  | -3.76 |  |  | 115 | -8.09 | 3.29 |  |  |
| M23 Breitstein Kapitulasi + Kesinambungan | SELARI | 122 | 102 | 26% | 22% | 0.07 | 0.55 | 10 | 110 | -1.25 | 9.41 | 1.1 | -0.7 |
| N22X14  | SELARI | 246 | 135 | 24% |  | -3.21 |  |  | 109 | -4.22 | 0.17 |  |  |
| N33X16  | SELARI | 228 | 142 | 28% |  | -3.82 |  |  | 106 | -9.24 | 2.74 |  |  |
| N25X17  | SELARI | 276 | 193 | 32% |  | -2.77 |  |  | 105 | -3.75 | -1.20 |  |  |
| N40X36  | SELARI | 210 | 123 | 30% |  | -2.26 |  |  | 105 | -7.04 | 3.72 |  |  |
| N33X14  | SELARI | 228 | 142 | 25% |  | -2.69 |  |  | 102 | -3.97 | -0.21 |  |  |
| N53X17  | SELARI | 266 | 198 | 33% |  | -2.88 |  |  | 98 | -3.88 | -1.40 |  |  |
| N38X36  | SELARI | 154 | 90 | 22% |  | -3.08 |  |  | 96 | -6.93 | 2.89 |  |  |
| N33X36  | SELARI | 223 | 141 | 28% |  | -3.10 |  |  | 95 | -9.53 | 2.80 |  |  |
| M118 Expansion Pivot (Cooper) | SELARI | 128 | 14 | 43% | 33% | 2.45 | 1.56 | 27 | 85 | -6.31 | 4.76 | 0.8 | 0.3 |
| M01 Bollinger Band + RSI | SELARI | 158 | 56 | 66% | 67% | 0.60 | 2.22 | 22 | 82 | 5.95 | -7.00 | -0.1 | -0.8 |
| N28X17  | SELARI | 342 | 202 | 33% |  | -2.31 |  |  | 80 | -1.11 | -1.99 |  |  |
| M132 Ascending Scallop (Bulkowski) | SELARI | 104 | 15 | 40% | 42% | -1.59 | 0.98 | 29 | 76 | -7.04 | 4.19 | -0.2 | -1.4 |
| N202X36  | SELARI | 153 | 73 | 36% |  | 0.99 |  |  | 71 | -4.77 | 3.05 |  |  |
| M133 Bull Hook (Crabel) | SELARI | 76 | 55 | 38% | 41% | -0.35 | 0.68 | 10 | 70 | -1.10 | 3.25 | -0.4 | -1.1 |
| M146 3-Bar Momentum Pattern | SELARI | 91 | 25 | 40% | 27% | 0.37 | 2.66 | 26 | 68 | -4.63 | 9.66 | 1.4 | -1.5 |
| N31X36  | SELARI | 185 | 130 | 27% |  | -3.87 |  |  | 67 | -11.08 | 1.63 |  |  |
| N57X16  | SELARI | 122 | 89 | 19% |  | -5.77 |  |  | 66 | -8.93 | 1.29 |  |  |
| M27 Price Action 4 Tiang | SELARI | 65 | 65 | 31% | 35% | -0.22 | 0.36 | 7 | 65 | -0.22 |  | -0.8 | -0.6 |
| N37X16  | SELARI | 113 | 71 | 41% |  | -1.71 |  |  | 62 | -6.42 | 5.93 |  |  |
| M100 Bulkowski Segi Empat & Segi Tiga Menaik | SELARI | 79 | 15 | 60% | 46% | 0.34 | 1.32 | 29 | 61 | -1.36 | -1.28 | 1.1 | -0.4 |
| N37X17  | SELARI | 115 | 71 | 44% |  | -0.37 |  |  | 61 | -1.59 | 1.88 |  |  |
| N37X36  | SELARI | 114 | 71 | 35% |  | -2.31 |  |  | 60 | -6.33 | 5.18 |  |  |
| N57X36  | SELARI | 121 | 89 | 24% |  | -5.44 |  |  | 59 | -10.03 | 1.79 |  |  |
| N35X36  | SELARI | 140 | 104 | 29% |  | -2.99 |  |  | 58 | -10.43 | 2.58 |  |  |
| N80X36  | SELARI | 124 | 93 | 28% |  | -3.00 |  |  | 53 | -10.39 | 2.87 |  |  |
| N37X14  | SELARI | 111 | 71 | 34% |  | -2.30 |  |  | 50 | -1.01 | -0.36 |  |  |
| M91 Stochastic Pop (Bernstein/Steckler) | SELARI | 55 | 40 | 30% | 42% | -3.57 | 1.63 | 18 | 45 | -4.20 | 2.59 | -1.5 | -2.0 |
| N50X14  | SELARI | 87 | 51 | 51% |  | 0.03 |  |  | 44 | 1.11 | -1.00 |  |  |
| N124X36  | SELARI | 77 | 57 | 35% |  | -1.67 |  |  | 40 | -7.44 | 8.19 |  |  |
| N39X36  | SELARI | 78 | 49 | 24% |  | -5.30 |  |  | 40 | -10.22 | 3.27 |  |  |
| N201X36  | SELARI | 84 | 41 | 27% |  | -3.29 |  |  | 38 | -7.64 | 2.34 |  |  |
| N64X17  | SELARI | 81 | 53 | 49% |  | -0.28 |  |  | 38 | -1.19 | 0.58 |  |  |
| M67 Rayner Teo: Ujian Ketiga pada Purata 50 | SELARI | 51 | 13 | 15% | 30% | 0.74 | 1.90 | 24 | 36 | -6.07 | 6.09 | -1.2 | -0.3 |
| N06X36  | SELARI | 63 | 35 | 9% |  | -5.89 |  |  | 36 | -7.17 | -2.12 |  |  |
| N64X16  | SELARI | 81 | 53 | 45% |  | -1.44 |  |  | 35 | -7.62 | 4.95 |  |  |
| N64X36  | SELARI | 81 | 53 | 43% |  | -1.34 |  |  | 35 | -7.18 | 4.67 |  |  |
| N51X36  | SELARI | 57 | 27 | 22% |  | -3.05 |  |  | 32 | -6.19 | 1.62 |  |  |
| N50X17  | SELARI | 87 | 51 | 41% |  | -1.22 |  |  | 31 | -0.82 | -0.68 |  |  |
| M143 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke MA5 selepas lilin naik panjang) | SELARI | 32 | 12 | 42% | 52% | -2.60 | 0.83 | 18 | 28 | -3.05 | 9.34 | -0.7 | -1.5 |
| N51X16  | SELARI | 53 | 26 | 27% |  | -2.82 |  |  | 28 | -7.61 | 2.36 |  |  |
| N64X14  | SELARI | 80 | 53 | 40% |  | -1.28 |  |  | 28 | -0.35 | -0.32 |  |  |
| N66X36  | SELARI | 77 | 59 | 29% |  | -3.65 |  |  | 27 | -14.12 | 3.34 |  |  |
| N119X13  | SELARI | 328 | 188 | 38% |  | -3.01 |  |  | 22 | 14.08 | -3.22 |  |  |
| N65X14  | SELARI | 39 | 32 | 28% |  | -3.45 |  |  | 15 | -3.94 | -2.01 |  |  |
| N203X36  | SELARI | 37 | 20 | 35% |  | -4.62 |  |  | 14 | -12.53 | 1.50 |  |  |
| N204X36  | SELARI | 33 | 11 | 45% |  | 1.02 |  |  | 14 | -5.12 | 6.46 |  |  |
| N16X13  | SELARI | 313 | 182 | 36% |  | -2.13 |  |  | 13 | 22.87 | -2.79 |  |  |
| N65X36  | SELARI | 39 | 32 | 31% |  | -2.91 |  |  | 13 | -14.90 | 3.99 |  |  |
| N55X13  | SELARI | 260 | 153 | 37% |  | -2.49 |  |  | 6 | 16.69 | -2.32 |  |  |
| N73X13  | SELARI | 287 | 174 | 36% |  | -2.43 |  |  | 6 | 26.00 | -2.94 |  |  |
| N19X13  | SELARI | 183 | 123 | 38% |  | -0.46 |  |  | 5 | 45.60 | -1.44 |  |  |
| N75X13  | SELARI | 329 | 189 | 35% |  | -2.55 |  |  | 5 | 28.20 | -2.64 |  |  |
| N119X15  | SELARI | 327 | 187 | 36% |  | -2.84 |  |  | 1 | 2.28 | -2.01 |  |  |
| N16X15  | SELARI | 313 | 182 | 36% |  | -1.80 |  |  | 1 | 10.32 | -1.59 |  |  |
| N42X15  | SELARI | 251 | 160 | 44% |  | 0.37 |  |  | 1 | 0.13 | 0.49 |  |  |
| N75X15  | SELARI | 329 | 189 | 35% |  | -2.51 |  |  | 1 | 0.51 | -2.16 |  |  |
| N124X15  | SELARI | 74 | 56 | 57% |  | 5.67 |  |  | 0 |  | 5.24 |  |  |

Nota: lajur "Tutup (awal)" dan "Purata tutup" ialah maklumat sahaja (berat sebelah ke arah kena henti), tidak dipakai dalam ujian.
