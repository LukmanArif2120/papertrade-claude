# Analisis prestasi sebenar Papertrade C lawan jangkaan backtest

Dijana oleh `WFO/kod/analisis_sebenar.py`. Sumber: semua `papertrade/claude*.csv` (51772 posisi sah; 31924 tutup, 19848 terbuka; 2026-10-08 hingga 2026-12-24). Jangkaan = registry set 431 bagi varian modul (dalam sampel bagi M115–M161).

Ujian hanya atas posisi MATANG (dibeli >= 1.5 x hari pegang jangkaan dan >= 14 hari lalu; tutup = untung akhir, terbuka = untung semasa) untuk elak bias pemilihan (yang tutup awal kebanyakannya kena henti). Ambang: >= 10 posisi matang. AMARAN = kadar menang (z) atau purata (t) < −2 berbanding jangkaan.

**Ringkasan:** 60 AMARAN, 117 SELARI, 53 data belum cukup.

| Kaedah | Status | n | Matang | Menang matang | Menang jangka | Purata matang % | Purata jangka % | Hari jangka | Tutup (awal) | Purata tutup % | Terbuka purata % | z | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M73 ADX(5) > 40 + Julat Terkecil 6 Hari | AMARAN | 514 | 414 | 59% | 63% | -0.43 | 0.18 | 5 | 478 | -0.12 | -0.67 | -1.8 | -2.1 |
| M14 Walking with the Whales | AMARAN | 511 | 288 | 7% | 21% | -1.25 | 1.52 | 15 | 417 | -2.20 | 8.93 | -5.8 | -6.1 |
| M159 Heikin-Ashi Trend | AMARAN | 476 | 376 | 33% | 40% | -1.07 | 0.17 | 6 | 414 | -1.13 | 3.15 | -2.9 | -2.8 |
| M92 CCI-50 | AMARAN | 506 | 323 | 43% | 49% | -1.39 | 1.17 | 13 | 403 | -2.16 | 4.10 | -2.1 | -6.0 |
| M03 BB Break + Divergence RSI | AMARAN | 488 | 372 | 56% | 56% | -0.81 | 0.58 | 8 | 395 | -0.52 | -0.60 | -0.2 | -3.3 |
| M13 Garis Trend Action/Safety Line | AMARAN | 493 | 327 | 29% | 34% | -1.21 | 0.97 | 11 | 392 | -2.29 | 5.15 | -1.9 | -4.0 |
| M20 EMA10/15 Crossover + Sudut | AMARAN | 455 | 366 | 28% | 39% | -1.15 | 0.22 | 7 | 390 | -1.14 | 1.98 | -4.2 | -4.1 |
| M116 2/20 EMA Breakout (Landry) | AMARAN | 434 | 322 | 38% | 50% | -1.85 | 0.40 | 9 | 357 | -1.92 | 1.23 | -4.3 | -5.3 |
| M15 Break & Retest + Henti ATR | AMARAN | 434 | 279 | 33% | 33% | -0.41 | 1.08 | 12 | 348 | -1.64 | 5.55 | -0.1 | -2.9 |
| M102 Stockbee SLTB | AMARAN | 429 | 268 | 14% | 18% | -1.44 | 1.34 | 16 | 346 | -3.20 | 8.64 | -1.8 | -5.7 |
| M70 Pecahan Hari Dalam | AMARAN | 389 | 293 | 10% | 11% | -0.30 | 0.84 | 10 | 336 | -1.65 | 9.04 | -0.8 | -2.9 |
| M161 EMA 10/21 + Supertrend (10,3) | AMARAN | 454 | 201 | 25% | 35% | -3.35 | 1.43 | 18 | 327 | -4.94 | 7.32 | -2.9 | -5.3 |
| M155 Market Cycle Strategy | AMARAN | 469 | 226 | 25% | 49% | -5.48 | 1.56 | 17 | 319 | -5.07 | 4.58 | -7.2 | -8.2 |
| M12 Parabolic SAR | AMARAN | 421 | 172 | 22% | 29% | -2.02 | 2.04 | 23 | 304 | -5.20 | 9.26 | -2.1 | -4.1 |
| M08 SMA20 + SMA200 | AMARAN | 364 | 242 | 28% | 32% | -0.81 | 1.07 | 12 | 297 | -2.00 | 6.27 | -1.3 | -3.1 |
| M19 Sneaky Pivot (proksi harian) | AMARAN | 380 | 276 | 34% | 44% | -1.76 | 0.27 | 11 | 295 | -2.30 | 2.14 | -3.4 | -3.4 |
| M156 Single Penetration (DiNapoli) | AMARAN | 330 | 249 | 39% | 52% | -1.30 | 0.69 | 9 | 291 | -1.14 | 3.12 | -3.9 | -3.3 |
| M66 IBD Undur Pertama ke Purata 50 Hari | AMARAN | 377 | 199 | 24% | 28% | -2.16 | 1.71 | 19 | 279 | -3.84 | 7.06 | -1.4 | -5.4 |
| M124 'Last' Stochastic Technique (ChartSchool) | AMARAN | 375 | 181 | 29% | 36% | -2.33 | 1.74 | 20 | 268 | -5.15 | 8.03 | -2.0 | -4.4 |
| M55 Guppy GMMA | AMARAN | 372 | 84 | 12% | 26% | -2.61 | 2.71 | 28 | 260 | -5.31 | 7.10 | -2.9 | -4.5 |
| M153 Range Leader | AMARAN | 300 | 227 | 36% | 43% | -1.91 | 0.18 | 6 | 259 | -1.86 | 2.66 | -2.3 | -4.0 |
| M111 Sistem Volatiliti Wilder | AMARAN | 369 | 82 | 40% | 39% | -1.01 | 2.39 | 30 | 245 | -6.67 | 5.65 | 0.3 | -3.5 |
| M36 Turtle 55/20 | AMARAN | 345 | 80 | 30% | 32% | -1.01 | 2.65 | 30 | 241 | -6.24 | 7.33 | -0.4 | -3.6 |
| M148 Natural Number Method | AMARAN | 273 | 210 | 20% | 35% | -2.66 | 0.50 | 10 | 234 | -2.83 | 3.79 | -4.6 | -7.7 |
| M99 Three Line Break | AMARAN | 305 | 177 | 28% | 40% | -1.22 | 1.17 | 16 | 222 | -3.83 | 6.99 | -3.2 | -2.3 |
| M123 CCI Correction (Lambert, ChartSchool) | AMARAN | 226 | 217 | 20% | 28% | -1.60 | 0.92 | 10 | 218 | -2.14 | 13.16 | -2.6 | -8.4 |
| M31 Band Walk (BB 20/2) | AMARAN | 331 | 41 | 24% | 43% | -5.89 | 3.30 | 32 | 215 | -6.40 | 7.19 | -2.4 | -4.9 |
| M02 MACD + SMA200 | AMARAN | 283 | 155 | 26% | 44% | -3.38 | 0.66 | 14 | 213 | -3.47 | 0.86 | -4.5 | -3.8 |
| M89 Chande 65sma-3cc | AMARAN | 296 | 127 | 24% | 34% | -2.55 | 1.83 | 26 | 213 | -5.36 | 5.49 | -2.3 | -5.6 |
| M106 DMI Wilder | AMARAN | 242 | 160 | 31% | 32% | -0.91 | 1.01 | 12 | 211 | -2.77 | 8.20 | -0.4 | -2.7 |
| M158 Doubly Adaptive Profit Targets | AMARAN | 327 | 43 | 37% | 34% | -0.65 | 2.94 | 30 | 210 | -5.77 | 5.70 | 0.4 | -2.5 |
| M57 Landry Trend Knockout (TKO) | AMARAN | 263 | 160 | 14% | 21% | -2.51 | 1.55 | 18 | 206 | -4.22 | 9.59 | -2.1 | -6.3 |
| M128 Inventory Retracement Bar (IRB, Rob Hoffman) | AMARAN | 257 | 164 | 31% | 34% | -1.04 | 0.55 | 12 | 201 | -2.34 | 5.86 | -0.7 | -2.8 |
| M160 Measured Move Up | AMARAN | 208 | 149 | 31% | 32% | -1.16 | 0.44 | 8 | 176 | -1.54 | 6.00 | -0.4 | -3.2 |
| M11 NR7 Breakout + Volume | AMARAN | 207 | 113 | 44% | 36% | -1.17 | 2.86 | 20 | 167 | -1.95 | 6.54 | 1.8 | -5.6 |
| M28 VWAP Separator + Kiss Pivot | AMARAN | 171 | 150 | 29% | 43% | -0.93 | 0.22 | 5 | 156 | -0.80 | 0.96 | -3.5 | -2.1 |
| M119 180 Bullish (Cooper) | AMARAN | 217 | 114 | 20% | 27% | -2.82 | 1.17 | 18 | 146 | -4.15 | 4.92 | -1.7 | -5.5 |
| M122 Moving Momentum (ChartSchool) | AMARAN | 223 | 77 | 9% | 35% | -5.67 | 1.79 | 24 | 146 | -7.13 | 5.50 | -4.8 | -7.1 |
| M90 Pring KST | AMARAN | 195 | 72 | 14% | 30% | -4.37 | 1.95 | 26 | 145 | -5.99 | 8.12 | -2.9 | -5.4 |
| M74 Lulus Baharu Trend Template Minervini | AMARAN | 171 | 104 | 18% | 24% | -0.85 | 2.72 | 20 | 143 | -3.39 | 10.17 | -1.4 | -3.6 |
| M131 Ross Hook (Joe Ross) | AMARAN | 244 | 28 | 21% | 30% | -2.46 | 2.35 | 30 | 133 | -6.76 | 6.74 | -1.0 | -2.5 |
| M95 Nisbah Kebaharuan High 52 Minggu (Bhootra & Hur) | AMARAN | 175 | 71 | 23% | 32% | -1.75 | 2.68 | 29 | 128 | -5.89 | 6.79 | -1.7 | -4.0 |
| M150 Trend Bar Failure (Brooks) | AMARAN | 142 | 98 | 26% | 37% | -1.36 | 0.54 | 13 | 125 | -2.20 | 5.93 | -2.4 | -3.1 |
| M139 均线首次粘合向上发散 (MA berhimpun kali pertama, berkipas naik) | AMARAN | 195 | 83 | 33% | 51% | -4.22 | 1.31 | 19 | 111 | -4.97 | 1.03 | -3.4 | -4.2 |
| M76 Undercut & Rally pada Low Penting | AMARAN | 133 | 104 | 27% | 37% | -2.19 | 0.67 | 9 | 111 | -2.46 | 3.91 | -2.1 | -5.0 |
| M04 BB Squeeze Breakout | AMARAN | 154 | 14 | 21% | 36% | -3.67 | 4.96 | 32 | 98 | -7.73 | 9.75 | -1.1 | -2.4 |
| M154 HOLP (High of Low Period) | AMARAN | 191 | 40 | 15% | 39% | -5.48 | 1.93 | 27 | 95 | -8.80 | 3.49 | -3.1 | -3.3 |
| M77 Undercut & Rally pada Purata Bergerak (MAU&R) | AMARAN | 120 | 61 | 20% | 25% | -1.18 | 2.69 | 15 | 94 | -2.76 | 7.93 | -0.9 | -3.7 |
| M118 Expansion Pivot (Cooper) | AMARAN | 143 | 38 | 26% | 33% | -1.61 | 1.56 | 27 | 91 | -6.19 | 6.23 | -0.8 | -2.1 |
| M127 Slingshot Bullish | AMARAN | 97 | 87 | 11% | 19% | -2.03 | 2.60 | 16 | 88 | -3.23 | 8.96 | -1.8 | -8.2 |
| M50 Elder Triple Screen | AMARAN | 101 | 68 | 15% | 23% | -3.00 | 1.80 | 18 | 86 | -4.33 | 12.74 | -1.6 | -5.3 |
| M32 Momentum Burst | AMARAN | 113 | 52 | 15% | 25% | -2.37 | 3.57 | 22 | 81 | -5.48 | 9.16 | -1.5 | -3.5 |
| M47 Holy Grail Raschke | AMARAN | 82 | 74 | 36% | 51% | -1.80 | 0.25 | 5 | 81 | -1.55 | 0.53 | -2.5 | -2.7 |
| M91 Stochastic Pop (Bernstein/Steckler) | AMARAN | 61 | 41 | 29% | 42% | -3.60 | 1.63 | 18 | 46 | -4.12 | 2.70 | -1.6 | -2.1 |
| M101 Bulkowski: Tiga lembah menaik | AMARAN | 63 | 15 | 20% | 35% | -6.90 | 3.46 | 33 | 44 | -7.89 | 11.25 | -1.2 | -5.2 |
| M140 猎豹出击 (Serangan Cheetah) | AMARAN | 81 | 11 | 18% | 36% | -5.02 | 5.31 | 25 | 43 | -7.57 | 7.64 | -1.2 | -3.7 |
| M115 Bow Tie (Landry) | AMARAN | 39 | 35 | 11% | 27% | -3.08 | 1.06 | 18 | 36 | -4.14 | 10.15 | -2.1 | -3.5 |
| M143 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke MA5 selepas lilin naik panjang) | AMARAN | 35 | 24 | 38% | 52% | -3.59 | 0.83 | 18 | 28 | -3.05 | 5.70 | -1.4 | -2.3 |
| M21 Marius 3 Persediaan (Pecahan+Jurang+Kesinambungan) | AMARAN | 19 | 15 | 20% | 26% | -1.73 | 2.57 | 8 | 15 | -2.10 | 4.03 | -0.5 | -5.7 |
| M44 Tapak Rata IBD | AMARAN | 16 | 10 | 30% | 30% | -3.79 | 0.39 | 28 | 14 | -5.79 | 8.31 | -0.0 | -2.2 |
| M82 Arthur Hill Rotasi Sasaran 10% | DATA BELUM CUKUP | 512 | 0 |  | 61% |  | 1.84 | 38 | 239 | -1.51 | -1.53 |  |  |
| M125 2-Bar Breakout | DATA BELUM CUKUP | 458 | 0 |  | 30% |  | 166.86 | 443 | 215 | -10.00 | 6.48 |  |  |
| M136 Short/Intermediate-term Low (Larry Williams) | DATA BELUM CUKUP | 433 | 0 |  | 24% |  | 112.90 | 343 | 214 | -10.26 | 5.32 |  |  |
| M54 IBD Power Trend | DATA BELUM CUKUP | 262 | 0 |  | 30% |  | 3.37 | 37 | 182 | -6.25 | 7.42 |  |  |
| M80 Radge Saluran Purata Bergerak (MAC) | DATA BELUM CUKUP | 350 | 0 |  | 36% |  | 8.91 | 66 | 178 | -8.86 | 6.92 |  |  |
| M93 Bollinger Kaedah II: %b + MFI | DATA BELUM CUKUP | 323 | 0 |  | 36% |  | 8.20 | 62 | 166 | -7.26 | 6.17 |  |  |
| M79 Radge: 20% Flipper | DATA BELUM CUKUP | 348 | 0 |  | 40% |  | 6.25 | 60 | 165 | -10.39 | 5.00 |  |  |
| M10 EMA3 + CCI + MACD | DATA BELUM CUKUP | 212 | 0 |  | 33% |  | 4.70 | 54 | 145 | -7.35 | 11.03 |  |  |
| M81 Bensdorp Long Trend High Momentum | DATA BELUM CUKUP | 175 | 0 |  | 32% |  | 8.56 | 105 | 143 | -12.20 | 10.36 |  |  |
| M137 Livermore System | DATA BELUM CUKUP | 204 | 0 |  | 35% |  | 4.22 | 37 | 129 | -7.09 | 7.82 |  |  |
| M88 O'Neil Shakeout +3 | DATA BELUM CUKUP | 165 | 8 | 25% | 32% | 2.59 | 5.56 | 32 | 110 | -7.72 | 10.54 |  |  |
| M145 Yum-Yum Continuation | DATA BELUM CUKUP | 276 | 0 |  | 25% |  | 80.48 | 356 | 105 | -13.00 | 4.21 |  |  |
| M26 Garis Trend Undur 3 Sentuhan + Pecahan | DATA BELUM CUKUP | 134 | 0 |  | 50% |  | 5.17 | 39 | 102 | -1.59 | 2.20 |  |  |
| M39 Radge Pecahan Bollinger 100 hari | DATA BELUM CUKUP | 261 | 0 |  | 37% |  | 9.11 | 96 | 98 | -15.35 | 4.63 |  |  |
| M149 3-Step Pullback | DATA BELUM CUKUP | 223 | 0 |  | 19% |  | 59.37 | 273 | 94 | -8.17 | 5.22 |  |  |
| M134 First Kiss After Daylight (Landry) | DATA BELUM CUKUP | 105 | 0 |  | 34% |  | 5.41 | 35 | 69 | -6.70 | 8.62 |  |  |
| M29 EMA3 + RSI75 + Stokastik | DATA BELUM CUKUP | 98 | 0 |  | 18% |  | 3.22 | 35 | 69 | -3.67 | 4.74 |  |  |
| M48 Cooper 1-2-3-4 | DATA BELUM CUKUP | 104 | 9 | 67% | 34% | 15.82 | 2.79 | 30 | 69 | -6.36 | 9.25 |  |  |
| M117 Landry Pullback (high 2 bulan) | DATA BELUM CUKUP | 156 | 0 |  | 21% |  | 45.52 | 287 | 62 | -9.97 | 6.59 |  |  |
| M147 Improved Three-Bar Pullback | DATA BELUM CUKUP | 158 | 0 |  | 31% |  | 91.01 | 442 | 60 | -14.81 | 2.01 |  |  |
| M09 Volumatic VIDYA Pivot Retest | DATA BELUM CUKUP | 72 | 9 | 22% | 23% | -5.96 | 1.85 | 30 | 56 | -7.08 | 3.48 |  |  |
| M68 Kell Base n' Break | DATA BELUM CUKUP | 74 | 0 |  | 36% |  | 1.35 | 35 | 44 | -8.54 | 4.76 |  |  |
| M152 Spike & Ledge | DATA BELUM CUKUP | 109 | 0 |  | 52% |  | 3.20 | 36 | 37 | -10.30 | -0.11 |  |  |
| M05 MACD Divergence + Pengesahan | DATA BELUM CUKUP | 60 | 0 |  | 35% |  | 10.85 | 108 | 33 | -10.23 | 2.83 |  |  |
| M59 Anjakan Julat RSI | DATA BELUM CUKUP | 60 | 0 |  | 34% |  | 3.10 | 37 | 33 | -10.17 | 4.70 |  |  |
| M107 Golden Cross SMA50/200 | DATA BELUM CUKUP | 59 | 0 |  | 32% |  | 15.43 | 110 | 30 | -11.01 | 1.59 |  |  |
| M142 Pecahan volum dari dasar (底部放量) | DATA BELUM CUKUP | 69 | 0 |  | 41% |  | 6.85 | 44 | 27 | -10.55 | 6.74 |  |  |
| M141 First Thrust (Landry) | DATA BELUM CUKUP | 44 | 0 |  | 39% |  | 4.05 | 37 | 25 | -12.48 | 5.57 |  |  |
| M78 Alvarez Pecahan Mingguan DTAYS | DATA BELUM CUKUP | 33 | 0 |  | 32% |  | 3.17 | 40 | 25 | -9.03 | 9.97 |  |  |
| M144 Screw Bar | DATA BELUM CUKUP | 24 | 3 | 33% | 41% | -4.04 | 7.68 | 23 | 22 | -2.35 | 4.72 |  |  |
| M129 Wick Play | DATA BELUM CUKUP | 45 | 0 |  | 38% |  | 2.60 | 38 | 20 | -11.35 | 5.20 |  |  |
| M126 Hidden Smash Day (beli, Larry Williams) | DATA BELUM CUKUP | 30 | 0 |  | 35% |  | 5.15 | 33 | 19 | -7.40 | 6.30 |  |  |
| M120 Reversal New Highs | DATA BELUM CUKUP | 21 | 9 | 33% | 27% | 0.04 | 1.15 | 28 | 17 | -4.82 | 9.40 |  |  |
| M84 Jarak purata bergerak MAD 21/200 | DATA BELUM CUKUP | 25 | 0 |  | 37% |  | 3.71 | 26 | 14 | -7.98 | 10.29 |  |  |
| M87 IBD Tapak Menaik | DATA BELUM CUKUP | 16 | 7 | 43% | 32% | 2.36 | 3.49 | 30 | 12 | -8.19 | 14.01 |  |  |
| M135 3rd Watch | DATA BELUM CUKUP | 18 | 0 |  | 39% |  | 2.05 | 35 | 10 | -17.07 | 5.44 |  |  |
| M52 Radge Weekend Trend Trader | DATA BELUM CUKUP | 9 | 0 |  | 37% |  | 5.19 | 37 | 9 | -13.59 |  |  |  |
| M41 FW Penyatuan Mingguan | DATA BELUM CUKUP | 35 | 0 |  | 36% |  | 15.03 | 117 | 8 | -13.37 | 0.44 |  |  |
| M130 多方炮 (dua lilin hijau mengapit satu merah) | DATA BELUM CUKUP | 21 | 0 |  | 25% |  | 92.22 | 261 | 7 | -13.96 | 4.52 |  |  |
| M157 Consolidation Pivot Breakout (versi angka) | DATA BELUM CUKUP | 12 | 0 |  | 14% |  | 32.05 | 179 | 6 | -7.22 | 1.95 |  |  |
| M96 Momo India: Ranking Sharpe 3/6/12 bulan | DATA BELUM CUKUP | 13 | 0 |  | 43% |  | 12.18 | 54 | 6 | -13.20 | 2.61 |  |  |
| M38 Darvas Kotak | DATA BELUM CUKUP | 34 | 0 |  | 49% |  | 18.79 | 210 | 5 | -18.96 | -0.82 |  |  |
| M121 High 2 bull flag (Brooks) | DATA BELUM CUKUP | 16 | 0 |  | 47% |  | 2.47 | 49 | 4 | -16.77 | 4.17 |  |  |
| M37 Weinstein Peringkat 2 | DATA BELUM CUKUP | 9 | 0 |  | 41% |  | 5.49 | 42 | 4 | -6.78 | 1.35 |  |  |
| M45 High 52 Minggu (George & Hwang) | DATA BELUM CUKUP | 12 | 0 |  | 32% |  | 12.81 | 61 | 4 | -9.63 | 5.18 |  |  |
| M64 O'Neil Tiga Minggu Ketat | DATA BELUM CUKUP | 6 | 3 | 33% | 34% | 5.17 | 1.68 | 31 | 3 | -5.14 | 9.08 |  |  |
| M07 Qullamaggie Breakout | DATA BELUM CUKUP | 2 | 2 | 0% | 20% | -3.04 | 1.05 | 8 | 2 | -3.04 |  |  |  |
| M138 直升机空中加油 (Helikopter isi minyak di udara) | DATA BELUM CUKUP | 11 | 0 |  | 45% |  | 4.60 | 46 | 1 | -9.77 | 1.17 |  |  |
| M51 O'Neil Cawan & Pemegang | DATA BELUM CUKUP | 4 | 0 |  | 39% |  | 3.12 | 35 | 1 | -7.27 | 6.47 |  |  |
| M56 Gray & Vogel Momentum Lancar (FIP) | DATA BELUM CUKUP | 4 | 0 |  | 43% |  | 19.93 | 72 | 1 | -20.00 | 3.52 |  |  |
| M104 High Tight Flag / Power Play | DATA BELUM CUKUP | 2 | 0 |  | 35% |  | 5.62 | 33 | 0 |  | 25.27 |  |  |
| M24 Rotasi Momentum ROC12 + SMA200 | DATA BELUM CUKUP | 1 | 0 |  | 54% |  | 28.88 | 65 | 0 |  | 4.68 |  |  |
| M94 Pecutan Momentum (Chen, Yu & Wang) | DATA BELUM CUKUP | 23 | 0 |  | 63% |  | 24.04 | 121 | 0 |  | -0.53 |  |  |
| M18 EMA9/21 Pullback | SELARI | 451 | 350 | 23% | 26% | -0.29 | 0.40 | 7 | 390 | -1.06 | 6.63 | -1.0 | -1.7 |
| N28X16  | SELARI | 391 | 243 | 36% |  | -1.11 |  |  | 344 | -1.67 | 6.88 |  |  |
| N28X36  | SELARI | 398 | 249 | 41% |  | -1.36 |  |  | 344 | -1.72 | 5.38 |  |  |
| N74X16  | SELARI | 370 | 230 | 45% |  | -0.36 |  |  | 334 | -1.33 | 9.60 |  |  |
| M35 Pocket Pivot Morales & Kacher | SELARI | 379 | 296 | 25% | 28% | -0.21 | 0.29 | 9 | 330 | -0.75 | 3.93 | -1.2 | -1.1 |
| N08X16  | SELARI | 417 | 260 | 38% |  | -0.18 |  |  | 320 | -2.37 | 7.22 |  |  |
| N08X36  | SELARI | 408 | 259 | 29% |  | -1.12 |  |  | 320 | -3.07 | 7.64 |  |  |
| M49 Ichimoku (Tutup Atas Awan + Tenkan Silang Kijun) | SELARI | 402 | 22 | 27% | 23% | -0.39 | 3.99 | 34 | 290 | -4.96 | 7.39 | 0.4 | -2.0 |
| N113X16  | SELARI | 356 | 214 | 46% |  | -0.10 |  |  | 282 | -1.99 | 5.80 |  |  |
| N41X16  | SELARI | 403 | 250 | 40% |  | -0.80 |  |  | 279 | -2.69 | 5.80 |  |  |
| N56X16  | SELARI | 388 | 244 | 38% |  | -0.83 |  |  | 279 | -3.21 | 7.06 |  |  |
| N76X16  | SELARI | 370 | 230 | 40% |  | -0.26 |  |  | 278 | -2.14 | 6.10 |  |  |
| N113X36  | SELARI | 356 | 214 | 44% |  | 0.28 |  |  | 277 | -2.33 | 6.19 |  |  |
| N56X36  | SELARI | 386 | 244 | 34% |  | -1.45 |  |  | 268 | -4.22 | 7.42 |  |  |
| N29X16  | SELARI | 393 | 244 | 37% |  | -1.23 |  |  | 266 | -3.67 | 5.58 |  |  |
| N41X36  | SELARI | 400 | 248 | 32% |  | -0.56 |  |  | 265 | -3.94 | 7.08 |  |  |
| N24X36  | SELARI | 380 | 240 | 33% |  | -1.65 |  |  | 251 | -4.32 | 6.54 |  |  |
| N45X16  | SELARI | 375 | 233 | 42% |  | 0.19 |  |  | 243 | -3.16 | 6.18 |  |  |
| M25 VWAP Wave (proksi harian) | SELARI | 276 | 207 | 26% | 30% | -0.10 | 0.42 | 10 | 240 | -0.89 | 3.92 | -1.3 | -0.9 |
| M105 Supertrend tulen | SELARI | 403 | 56 | 48% | 39% | 1.84 | 2.44 | 32 | 237 | -6.76 | 6.26 | 1.4 | -0.5 |
| N48X36  | SELARI | 311 | 194 | 46% |  | -0.16 |  |  | 235 | -1.87 | 3.98 |  |  |
| N75X17  | SELARI | 369 | 229 | 40% |  | -1.89 |  |  | 231 | 1.17 | -4.03 |  |  |
| N76X36  | SELARI | 370 | 230 | 23% |  | -1.04 |  |  | 231 | -5.31 | 7.06 |  |  |
| N56X17  | SELARI | 384 | 244 | 37% |  | -1.33 |  |  | 230 | -2.15 | 1.79 |  |  |
| N42X36  | SELARI | 304 | 195 | 42% |  | -1.51 |  |  | 228 | -2.66 | 7.34 |  |  |
| N36X16  | SELARI | 359 | 220 | 40% |  | -1.27 |  |  | 227 | -3.89 | 5.40 |  |  |
| N29X36  | SELARI | 387 | 242 | 27% |  | -1.58 |  |  | 226 | -6.58 | 7.08 |  |  |
| N54X36  | SELARI | 381 | 238 | 31% |  | -1.29 |  |  | 226 | -6.04 | 7.04 |  |  |
| N42X16  | SELARI | 307 | 198 | 44% |  | -1.37 |  |  | 224 | -2.61 | 6.49 |  |  |
| N45X36  | SELARI | 373 | 232 | 40% |  | -0.86 |  |  | 218 | -5.66 | 7.33 |  |  |
| N27X16  | SELARI | 369 | 230 | 37% |  | -0.96 |  |  | 217 | -3.34 | 4.16 |  |  |
| N36X36  | SELARI | 359 | 220 | 38% |  | -0.97 |  |  | 214 | -4.61 | 5.67 |  |  |
| N28X14  | SELARI | 382 | 242 | 38% |  | -2.10 |  |  | 207 | 0.45 | -2.07 |  |  |
| N09X36  | SELARI | 343 | 215 | 26% |  | -1.52 |  |  | 200 | -5.45 | 5.78 |  |  |
| N36X14  | SELARI | 360 | 220 | 36% |  | -1.80 |  |  | 199 | -1.77 | 0.36 |  |  |
| N43X36  | SELARI | 344 | 216 | 26% |  | -1.77 |  |  | 199 | -5.92 | 5.69 |  |  |
| N47X16  | SELARI | 353 | 220 | 34% |  | -1.41 |  |  | 198 | -5.26 | 5.48 |  |  |
| N24X17  | SELARI | 363 | 240 | 38% |  | -2.05 |  |  | 197 | -2.51 | 1.35 |  |  |
| N75X14  | SELARI | 369 | 229 | 52% |  | -1.04 |  |  | 196 | 4.53 | -4.83 |  |  |
| N53X36  | SELARI | 301 | 236 | 34% |  | -2.47 |  |  | 181 | -5.82 | 5.64 |  |  |
| N25X36  | SELARI | 313 | 233 | 34% |  | -2.13 |  |  | 180 | -6.11 | 5.76 |  |  |
| N47X36  | SELARI | 352 | 220 | 30% |  | -2.10 |  |  | 180 | -6.76 | 5.36 |  |  |
| N42X17  | SELARI | 301 | 195 | 44% |  | -1.36 |  |  | 177 | 0.14 | -0.23 |  |  |
| N27X36  | SELARI | 370 | 230 | 35% |  | -1.11 |  |  | 176 | -6.45 | 5.46 |  |  |
| N24X16  | SELARI | 352 | 240 | 31% |  | -1.35 |  |  | 168 | -6.89 | 5.59 |  |  |
| N54X16  | SELARI | 393 | 244 | 33% |  | -0.92 |  |  | 165 | -7.79 | 5.10 |  |  |
| N68X16  | SELARI | 269 | 167 | 39% |  | -0.94 |  |  | 161 | -4.53 | 5.13 |  |  |
| N07X16  | SELARI | 285 | 178 | 37% |  | -2.10 |  |  | 160 | -6.34 | 5.58 |  |  |
| N40X16  | SELARI | 281 | 171 | 43% |  | -0.50 |  |  | 160 | -3.26 | 4.74 |  |  |
| N07X36  | SELARI | 281 | 177 | 32% |  | -2.07 |  |  | 156 | -7.08 | 6.08 |  |  |
| N42X14  | SELARI | 293 | 191 | 47% |  | -0.63 |  |  | 154 | 1.52 | -0.04 |  |  |
| N68X36  | SELARI | 265 | 167 | 36% |  | -1.16 |  |  | 154 | -5.66 | 5.18 |  |  |
| N53X16  | SELARI | 279 | 235 | 29% |  | -2.22 |  |  | 153 | -6.94 | 5.98 |  |  |
| N25X16  | SELARI | 294 | 233 | 31% |  | -1.70 |  |  | 151 | -7.02 | 5.88 |  |  |
| N25X17  | SELARI | 291 | 233 | 36% |  | -2.18 |  |  | 146 | -3.16 | 0.75 |  |  |
| M33 Supertrend + SMA10 | SELARI | 227 | 12 | 42% | 40% | -0.23 | 1.65 | 33 | 139 | -7.46 | 4.59 | 0.1 | -0.6 |
| N22X14  | SELARI | 284 | 171 | 28% |  | -1.89 |  |  | 139 | -3.99 | 2.15 |  |  |
| N53X17  | SELARI | 274 | 231 | 36% |  | -2.56 |  |  | 137 | -3.27 | 0.44 |  |  |
| M151 Outside Bar Failure | SELARI | 194 | 54 | 28% | 27% | 0.69 | 1.93 | 26 | 134 | -4.43 | 6.54 | 0.2 | -0.8 |
| N22X36  | SELARI | 282 | 170 | 36% |  | -1.94 |  |  | 134 | -7.50 | 4.86 |  |  |
| N33X14  | SELARI | 260 | 171 | 31% |  | -1.46 |  |  | 134 | -3.42 | 2.27 |  |  |
| N22X16  | SELARI | 284 | 170 | 38% |  | -2.22 |  |  | 131 | -7.24 | 4.34 |  |  |
| N28X17  | SELARI | 382 | 242 | 38% |  | -1.60 |  |  | 131 | -1.44 | -0.56 |  |  |
| M34 Carter TTM Squeeze | SELARI | 181 | 56 | 39% | 34% | -0.15 | 2.38 | 30 | 129 | -4.79 | 8.45 | 0.9 | -1.7 |
| M30 BB Free Bar + Himpitan 50/2.5 | SELARI | 162 | 14 | 29% | 37% | -0.27 | 3.80 | 34 | 116 | -6.84 | 9.01 | -0.6 | -1.8 |
| N40X36  | SELARI | 251 | 150 | 28% |  | -1.87 |  |  | 116 | -6.68 | 4.66 |  |  |
| M23 Breitstein Kapitulasi + Kesinambungan | SELARI | 127 | 106 | 25% | 22% | 0.06 | 0.55 | 10 | 114 | -1.22 | 9.67 | 0.8 | -0.7 |
| N33X16  | SELARI | 259 | 171 | 35% |  | -2.57 |  |  | 114 | -8.92 | 4.26 |  |  |
| N38X36  | SELARI | 193 | 112 | 21% |  | -3.12 |  |  | 112 | -6.61 | 3.68 |  |  |
| N33X36  | SELARI | 256 | 168 | 38% |  | -1.90 |  |  | 106 | -9.30 | 4.55 |  |  |
| M01 Bollinger Band + RSI | SELARI | 162 | 85 | 60% | 67% | 0.83 | 2.22 | 22 | 101 | 4.62 | -5.45 | -1.3 | -0.8 |
| M06 Minervini VCP Breakout | SELARI | 126 | 33 | 33% | 33% | -0.29 | 2.49 | 29 | 88 | -7.18 | 7.52 | 0.0 | -1.3 |
| N202X36  | SELARI | 157 | 87 | 40% |  | 1.16 |  |  | 81 | -4.55 | 5.66 |  |  |
| M132 Ascending Scallop (Bulkowski) | SELARI | 109 | 40 | 40% | 42% | -1.84 | 0.98 | 29 | 79 | -6.04 | 4.37 | -0.3 | -1.8 |
| M133 Bull Hook (Crabel) | SELARI | 90 | 63 | 38% | 41% | -0.43 | 0.68 | 10 | 79 | -1.04 | 4.09 | -0.5 | -1.3 |
| M146 3-Bar Momentum Pattern | SELARI | 103 | 45 | 29% | 27% | -0.06 | 2.66 | 26 | 72 | -4.36 | 9.88 | 0.2 | -2.0 |
| M27 Price Action 4 Tiang | SELARI | 85 | 65 | 31% | 35% | -0.22 | 0.36 | 7 | 72 | -0.30 | 0.38 | -0.8 | -0.6 |
| N37X17  | SELARI | 117 | 89 | 46% |  | 0.36 |  |  | 72 | -1.58 | 3.71 |  |  |
| N31X36  | SELARI | 198 | 151 | 36% |  | -2.60 |  |  | 71 | -11.10 | 3.94 |  |  |
| N57X16  | SELARI | 133 | 95 | 24% |  | -4.70 |  |  | 69 | -8.58 | 3.46 |  |  |
| N37X16  | SELARI | 114 | 89 | 45% |  | -0.66 |  |  | 67 | -5.88 | 7.82 |  |  |
| N37X36  | SELARI | 115 | 89 | 42% |  | -0.12 |  |  | 66 | -5.85 | 8.15 |  |  |
| N57X36  | SELARI | 132 | 95 | 28% |  | -4.19 |  |  | 63 | -9.92 | 4.51 |  |  |
| M100 Bulkowski Segi Empat & Segi Tiga Menaik | SELARI | 84 | 36 | 50% | 46% | 0.02 | 1.32 | 29 | 62 | -1.28 | 0.62 | 0.4 | -0.9 |
| N35X36  | SELARI | 146 | 119 | 37% |  | -2.26 |  |  | 62 | -10.22 | 4.88 |  |  |
| N37X14  | SELARI | 112 | 88 | 40% |  | -0.25 |  |  | 61 | -1.46 | 1.58 |  |  |
| N50X14  | SELARI | 98 | 69 | 52% |  | 0.78 |  |  | 58 | 1.42 | 0.46 |  |  |
| N80X36  | SELARI | 130 | 105 | 37% |  | -2.38 |  |  | 55 | -10.35 | 5.01 |  |  |
| N50X17  | SELARI | 98 | 69 | 49% |  | 0.10 |  |  | 48 | -1.15 | 2.31 |  |  |
| N39X36  | SELARI | 103 | 60 | 33% |  | -3.93 |  |  | 44 | -9.55 | 3.40 |  |  |
| N64X17  | SELARI | 83 | 61 | 51% |  | -0.28 |  |  | 44 | -1.57 | 1.72 |  |  |
| N06X36  | SELARI | 70 | 49 | 12% |  | -4.22 |  |  | 41 | -6.94 | 0.80 |  |  |
| N124X36  | SELARI | 77 | 60 | 37% |  | -1.01 |  |  | 41 | -7.31 | 9.97 |  |  |
| N201X36  | SELARI | 118 | 51 | 27% |  | -2.26 |  |  | 40 | -7.81 | 3.56 |  |  |
| N64X36  | SELARI | 82 | 61 | 49% |  | -0.13 |  |  | 38 | -6.82 | 6.79 |  |  |
| M67 Rayner Teo: Ujian Ketiga pada Purata 50 | SELARI | 53 | 16 | 12% | 30% | -0.44 | 1.90 | 24 | 37 | -5.93 | 8.29 | -1.5 | -0.6 |
| N64X16  | SELARI | 82 | 61 | 48% |  | -0.98 |  |  | 37 | -7.14 | 5.77 |  |  |
| N51X36  | SELARI | 62 | 38 | 26% |  | -3.04 |  |  | 36 | -6.10 | 4.61 |  |  |
| N64X14  | SELARI | 81 | 61 | 46% |  | -0.47 |  |  | 36 | -1.53 | 1.53 |  |  |
| M46 Jurang Naik Boleh Beli (Buyable Gap Up) | SELARI | 41 | 30 | 20% | 23% | -0.00 | 2.81 | 22 | 32 | -4.34 | 14.34 | -0.4 | -1.3 |
| N51X16  | SELARI | 58 | 37 | 27% |  | -2.92 |  |  | 30 | -7.18 | 3.98 |  |  |
| N66X36  | SELARI | 79 | 64 | 44% |  | -2.61 |  |  | 30 | -13.55 | 6.34 |  |  |
| N119X13  | SELARI | 368 | 228 | 45% |  | -1.49 |  |  | 29 | 13.31 | -1.41 |  |  |
| N65X14  | SELARI | 39 | 34 | 38% |  | -1.47 |  |  | 16 | -3.82 | 0.62 |  |  |
| N16X13  | SELARI | 343 | 213 | 44% |  | -1.40 |  |  | 15 | 24.79 | -1.33 |  |  |
| N203X36  | SELARI | 51 | 24 | 33% |  | -2.31 |  |  | 15 | -12.56 | 4.09 |  |  |
| N204X36  | SELARI | 37 | 21 | 48% |  | 6.49 |  |  | 15 | -5.01 | 7.91 |  |  |
| N65X36  | SELARI | 39 | 34 | 47% |  | -0.76 |  |  | 13 | -14.90 | 6.56 |  |  |
| N19X13  | SELARI | 183 | 123 | 51% |  | 1.15 |  |  | 7 | 40.62 | 0.41 |  |  |
| N73X13  | SELARI | 304 | 192 | 43% |  | -1.56 |  |  | 7 | 28.83 | -1.43 |  |  |
| N75X13  | SELARI | 369 | 229 | 41% |  | -1.24 |  |  | 7 | 33.27 | -1.27 |  |  |
| N55X13  | SELARI | 273 | 173 | 45% |  | -1.24 |  |  | 6 | 16.69 | -0.93 |  |  |
| N119X15  | SELARI | 367 | 227 | 42% |  | -1.33 |  |  | 1 | 2.28 | -0.11 |  |  |
| N16X15  | SELARI | 343 | 213 | 44% |  | -0.98 |  |  | 1 | 10.32 | 0.06 |  |  |
| N42X15  | SELARI | 276 | 187 | 51% |  | 1.35 |  |  | 1 | 0.13 | 1.83 |  |  |
| N75X15  | SELARI | 369 | 229 | 41% |  | -1.06 |  |  | 1 | 0.51 | -0.51 |  |  |
| N124X15  | SELARI | 74 | 59 | 58% |  | 5.45 |  |  | 0 |  | 5.66 |  |  |

Nota: lajur "Tutup (awal)" dan "Purata tutup" ialah maklumat sahaja (berat sebelah ke arah kena henti), tidak dipakai dalam ujian.
