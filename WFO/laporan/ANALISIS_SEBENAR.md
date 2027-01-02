# Analisis prestasi sebenar Papertrade C lawan jangkaan backtest

Dijana oleh `WFO/kod/analisis_sebenar.py`. Sumber: semua `papertrade/claude*.csv` (55731 posisi sah; 34664 tutup, 21067 terbuka; 2026-10-08 hingga 2026-12-31). Jangkaan = registry set 431 bagi varian modul (dalam sampel bagi M115–M161).

Ujian hanya atas posisi MATANG (dibeli >= 1.5 x hari pegang jangkaan dan >= 14 hari lalu; tutup = untung akhir, terbuka = untung semasa) untuk elak bias pemilihan (yang tutup awal kebanyakannya kena henti). Ambang: >= 10 posisi matang. AMARAN = kadar menang (z) atau purata (t) < −2 berbanding jangkaan.

**Ringkasan:** 72 AMARAN, 112 SELARI, 46 data belum cukup.

| Kaedah | Status | n | Matang | Menang matang | Menang jangka | Purata matang % | Purata jangka % | Hari jangka | Tutup (awal) | Purata tutup % | Terbuka purata % | z | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M14 Walking with the Whales | AMARAN | 557 | 332 | 9% | 21% | -0.77 | 1.52 | 15 | 476 | -2.11 | 9.06 | -5.6 | -4.8 |
| M159 Heikin-Ashi Trend | AMARAN | 516 | 426 | 35% | 40% | -0.66 | 0.17 | 6 | 462 | -0.70 | 0.07 | -2.3 | -2.0 |
| M20 EMA10/15 Crossover + Sudut | AMARAN | 487 | 405 | 29% | 39% | -0.97 | 0.22 | 7 | 427 | -0.98 | 0.18 | -4.1 | -3.8 |
| M13 Garis Trend Action/Safety Line | AMARAN | 529 | 371 | 29% | 34% | -1.10 | 0.97 | 11 | 423 | -2.10 | 3.91 | -2.4 | -3.9 |
| M92 CCI-50 | AMARAN | 539 | 377 | 41% | 49% | -1.57 | 1.17 | 13 | 421 | -2.06 | 1.80 | -3.1 | -6.6 |
| M03 BB Break + Divergence RSI | AMARAN | 518 | 412 | 53% | 56% | -1.05 | 0.58 | 8 | 417 | -0.76 | -2.15 | -1.2 | -4.1 |
| M116 2/20 EMA Breakout (Landry) | AMARAN | 474 | 353 | 38% | 50% | -1.83 | 0.40 | 9 | 387 | -1.66 | 0.15 | -4.5 | -5.4 |
| M102 Stockbee SLTB | AMARAN | 455 | 305 | 13% | 18% | -1.50 | 1.34 | 16 | 377 | -3.04 | 8.75 | -2.3 | -6.4 |
| M70 Pecahan Hari Dalam | AMARAN | 422 | 323 | 9% | 11% | -0.35 | 0.84 | 10 | 372 | -1.57 | 9.71 | -1.2 | -3.2 |
| M15 Break & Retest + Henti ATR | AMARAN | 472 | 316 | 32% | 33% | -0.43 | 1.08 | 12 | 371 | -1.72 | 3.97 | -0.6 | -2.8 |
| M155 Market Cycle Strategy | AMARAN | 509 | 269 | 28% | 49% | -4.87 | 1.56 | 17 | 348 | -3.77 | 0.83 | -7.0 | -8.3 |
| M161 EMA 10/21 + Supertrend (10,3) | AMARAN | 489 | 250 | 24% | 35% | -3.17 | 1.43 | 18 | 344 | -4.76 | 5.31 | -3.4 | -5.8 |
| M08 SMA20 + SMA200 | AMARAN | 391 | 270 | 27% | 32% | -1.00 | 1.07 | 12 | 342 | -1.96 | 7.68 | -1.6 | -3.9 |
| M19 Sneaky Pivot (proksi harian) | AMARAN | 388 | 302 | 33% | 44% | -1.94 | 0.27 | 11 | 324 | -2.01 | -0.21 | -3.9 | -4.0 |
| M12 Parabolic SAR | AMARAN | 450 | 214 | 23% | 29% | -1.64 | 2.04 | 23 | 318 | -5.12 | 7.51 | -2.0 | -4.0 |
| M156 Single Penetration (DiNapoli) | AMARAN | 344 | 289 | 40% | 52% | -1.07 | 0.69 | 9 | 316 | -0.73 | -0.71 | -3.8 | -3.2 |
| M49 Ichimoku (Tutup Atas Awan + Tenkan Silang Kijun) | AMARAN | 420 | 67 | 16% | 23% | -1.53 | 3.99 | 34 | 309 | -4.76 | 6.39 | -1.3 | -3.9 |
| M66 IBD Undur Pertama ke Purata 50 Hari | AMARAN | 396 | 215 | 23% | 28% | -2.00 | 1.71 | 19 | 301 | -3.75 | 6.20 | -1.6 | -5.1 |
| M153 Range Leader | AMARAN | 322 | 258 | 38% | 43% | -1.34 | 0.18 | 6 | 288 | -1.34 | 0.25 | -1.5 | -3.0 |
| M124 'Last' Stochastic Technique (ChartSchool) | AMARAN | 406 | 207 | 27% | 36% | -2.73 | 1.74 | 20 | 285 | -4.96 | 5.59 | -2.8 | -5.3 |
| M55 Guppy GMMA | AMARAN | 392 | 127 | 13% | 26% | -3.30 | 2.71 | 28 | 278 | -5.15 | 6.34 | -3.2 | -5.6 |
| M111 Sistem Volatiliti Wilder | AMARAN | 402 | 127 | 32% | 39% | -2.65 | 2.39 | 30 | 260 | -6.38 | 3.40 | -1.5 | -6.1 |
| M25 VWAP Wave (proksi harian) | AMARAN | 286 | 236 | 24% | 30% | -0.23 | 0.42 | 10 | 254 | -0.72 | 3.04 | -2.0 | -1.2 |
| M36 Turtle 55/20 | AMARAN | 360 | 130 | 25% | 32% | -2.90 | 2.65 | 30 | 250 | -6.12 | 5.90 | -1.8 | -6.6 |
| M148 Natural Number Method | AMARAN | 287 | 229 | 20% | 35% | -2.58 | 0.50 | 10 | 246 | -2.77 | 3.61 | -4.8 | -7.9 |
| M02 MACD + SMA200 | AMARAN | 313 | 181 | 29% | 44% | -2.81 | 0.66 | 14 | 243 | -2.81 | -1.13 | -4.0 | -3.6 |
| M105 Supertrend tulen | AMARAN | 429 | 102 | 41% | 39% | 0.02 | 2.44 | 32 | 243 | -6.82 | 4.13 | 0.5 | -2.6 |
| M99 Three Line Break | AMARAN | 327 | 206 | 28% | 40% | -1.02 | 1.17 | 16 | 231 | -3.78 | 6.44 | -3.5 | -2.2 |
| M106 DMI Wilder | AMARAN | 250 | 197 | 24% | 32% | -1.55 | 1.01 | 12 | 223 | -2.77 | 8.43 | -2.3 | -4.3 |
| M158 Doubly Adaptive Profit Targets | AMARAN | 350 | 90 | 31% | 34% | -2.46 | 2.94 | 30 | 222 | -5.64 | 4.11 | -0.7 | -5.2 |
| M31 Band Walk (BB 20/2) | AMARAN | 351 | 95 | 34% | 43% | -1.78 | 3.30 | 32 | 222 | -5.94 | 4.77 | -1.8 | -3.3 |
| M123 CCI Correction (Lambert, ChartSchool) | AMARAN | 226 | 226 | 20% | 28% | -1.62 | 0.92 | 10 | 218 | -2.14 | 12.39 | -2.4 | -8.9 |
| M57 Landry Trend Knockout (TKO) | AMARAN | 267 | 180 | 14% | 21% | -2.41 | 1.55 | 18 | 218 | -4.04 | 11.02 | -2.4 | -6.7 |
| M89 Chande 65sma-3cc | AMARAN | 310 | 155 | 23% | 34% | -3.14 | 1.83 | 26 | 215 | -5.33 | 3.39 | -3.0 | -6.0 |
| M128 Inventory Retracement Bar (IRB, Rob Hoffman) | AMARAN | 273 | 193 | 28% | 34% | -1.16 | 0.55 | 12 | 213 | -2.22 | 4.69 | -1.7 | -3.1 |
| M160 Measured Move Up | AMARAN | 221 | 155 | 30% | 32% | -1.15 | 0.44 | 8 | 195 | -1.36 | 4.04 | -0.5 | -3.2 |
| M11 NR7 Breakout + Volume | AMARAN | 219 | 124 | 44% | 36% | -1.18 | 2.86 | 20 | 176 | -1.92 | 5.36 | 1.7 | -5.8 |
| M119 180 Bullish (Cooper) | AMARAN | 243 | 130 | 18% | 27% | -2.74 | 1.17 | 18 | 173 | -3.63 | 3.47 | -2.3 | -5.8 |
| M28 VWAP Separator + Kiss Pivot | AMARAN | 175 | 159 | 32% | 43% | -0.68 | 0.22 | 5 | 168 | -0.85 | -0.78 | -2.7 | -1.7 |
| M122 Moving Momentum (ChartSchool) | AMARAN | 259 | 94 | 13% | 35% | -5.43 | 1.79 | 24 | 161 | -6.52 | 3.73 | -4.5 | -7.2 |
| M90 Pring KST | AMARAN | 216 | 90 | 13% | 30% | -4.43 | 1.95 | 26 | 152 | -5.98 | 6.03 | -3.4 | -6.3 |
| M74 Lulus Baharu Trend Template Minervini | AMARAN | 180 | 117 | 17% | 24% | -0.91 | 2.72 | 20 | 150 | -3.39 | 9.97 | -1.8 | -3.8 |
| M151 Outside Bar Failure | AMARAN | 205 | 77 | 19% | 27% | -0.87 | 1.93 | 26 | 140 | -4.42 | 4.37 | -1.4 | -2.5 |
| M33 Supertrend + SMA10 | AMARAN | 229 | 45 | 38% | 40% | -1.80 | 1.65 | 33 | 140 | -7.46 | 2.51 | -0.3 | -2.2 |
| M131 Ross Hook (Joe Ross) | AMARAN | 255 | 70 | 20% | 30% | -1.85 | 2.35 | 30 | 138 | -6.72 | 5.27 | -1.8 | -3.0 |
| M139 均线首次粘合向上发散 (MA berhimpun kali pertama, berkipas naik) | AMARAN | 201 | 93 | 32% | 51% | -3.81 | 1.31 | 19 | 138 | -3.99 | -1.08 | -3.6 | -4.1 |
| M34 Carter TTM Squeeze | AMARAN | 197 | 87 | 32% | 34% | -1.33 | 2.38 | 30 | 133 | -4.64 | 5.65 | -0.3 | -2.8 |
| M95 Nisbah Kebaharuan High 52 Minggu (Bhootra & Hur) | AMARAN | 182 | 94 | 17% | 32% | -2.77 | 2.68 | 29 | 131 | -5.87 | 6.60 | -3.1 | -5.1 |
| M150 Trend Bar Failure (Brooks) | AMARAN | 152 | 113 | 25% | 37% | -1.31 | 0.54 | 13 | 130 | -2.09 | 2.44 | -2.7 | -2.9 |
| M30 BB Free Bar + Himpitan 50/2.5 | AMARAN | 163 | 46 | 30% | 37% | -1.73 | 3.80 | 34 | 123 | -6.36 | 7.94 | -0.9 | -4.0 |
| M76 Undercut & Rally pada Low Penting | AMARAN | 136 | 105 | 27% | 37% | -2.24 | 0.67 | 9 | 120 | -2.34 | 3.39 | -2.2 | -5.3 |
| M01 Bollinger Band + RSI | AMARAN | 162 | 102 | 57% | 67% | 0.02 | 2.22 | 22 | 114 | 3.93 | -8.79 | -2.1 | -1.5 |
| M04 BB Squeeze Breakout | AMARAN | 155 | 36 | 28% | 36% | -1.57 | 4.96 | 32 | 104 | -7.19 | 8.66 | -1.0 | -3.3 |
| M154 HOLP (High of Low Period) | AMARAN | 193 | 58 | 16% | 39% | -5.47 | 1.93 | 27 | 103 | -8.03 | 2.29 | -3.7 | -4.3 |
| M77 Undercut & Rally pada Purata Bergerak (MAU&R) | AMARAN | 121 | 71 | 21% | 25% | -1.01 | 2.69 | 15 | 96 | -2.76 | 7.30 | -0.7 | -3.6 |
| M118 Expansion Pivot (Cooper) | AMARAN | 143 | 56 | 27% | 33% | -2.71 | 1.56 | 27 | 95 | -6.16 | 5.38 | -0.9 | -3.9 |
| M127 Slingshot Bullish | AMARAN | 97 | 87 | 10% | 19% | -2.24 | 2.60 | 16 | 90 | -3.23 | 9.77 | -2.1 | -9.5 |
| M50 Elder Triple Screen | AMARAN | 101 | 79 | 13% | 23% | -3.04 | 1.80 | 18 | 90 | -4.24 | 16.97 | -2.2 | -5.8 |
| M132 Ascending Scallop (Bulkowski) | AMARAN | 112 | 64 | 28% | 42% | -4.49 | 0.98 | 29 | 87 | -5.42 | 3.81 | -2.2 | -4.7 |
| M32 Momentum Burst | AMARAN | 117 | 58 | 16% | 25% | -2.69 | 3.57 | 22 | 83 | -5.47 | 8.89 | -1.6 | -4.0 |
| M47 Holy Grail Raschke | AMARAN | 82 | 77 | 39% | 51% | -1.55 | 0.25 | 5 | 81 | -1.55 | 6.41 | -2.1 | -2.4 |
| M146 3-Bar Momentum Pattern | AMARAN | 109 | 68 | 31% | 27% | -0.36 | 2.66 | 26 | 77 | -4.33 | 10.10 | 0.7 | -2.2 |
| M09 Volumatic VIDYA Pivot Retest | AMARAN | 77 | 17 | 12% | 23% | -6.62 | 1.85 | 30 | 60 | -6.94 | 2.49 | -1.1 | -4.1 |
| M91 Stochastic Pop (Bernstein/Steckler) | AMARAN | 62 | 42 | 29% | 42% | -3.75 | 1.63 | 18 | 49 | -4.40 | 4.29 | -1.7 | -2.2 |
| M140 猎豹出击 (Serangan Cheetah) | AMARAN | 83 | 33 | 21% | 36% | -4.33 | 5.31 | 25 | 48 | -7.15 | 5.99 | -1.8 | -4.8 |
| M115 Bow Tie (Landry) | AMARAN | 40 | 36 | 11% | 27% | -3.12 | 1.06 | 18 | 39 | -3.96 | 23.08 | -2.2 | -4.0 |
| M67 Rayner Teo: Ujian Ketiga pada Purata 50 | AMARAN | 54 | 28 | 11% | 30% | -3.13 | 1.90 | 24 | 39 | -5.73 | 9.00 | -2.3 | -2.2 |
| M143 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke MA5 selepas lilin naik panjang) | AMARAN | 35 | 28 | 43% | 52% | -3.05 | 0.83 | 18 | 28 | -3.05 | 4.90 | -1.0 | -2.2 |
| M120 Reversal New Highs | AMARAN | 21 | 14 | 21% | 27% | -3.52 | 1.15 | 28 | 17 | -4.82 | 9.87 | -0.5 | -2.1 |
| M21 Marius 3 Persediaan (Pecahan+Jurang+Kesinambungan) | AMARAN | 19 | 16 | 25% | 26% | -1.27 | 2.57 | 8 | 17 | -1.81 | 5.34 | -0.1 | -4.5 |
| M84 Jarak purata bergerak MAD 21/200 | AMARAN | 25 | 10 | 20% | 37% | -5.12 | 3.71 | 26 | 15 | -6.47 | 9.85 | -1.1 | -2.2 |
| M44 Tapak Rata IBD | AMARAN | 17 | 11 | 27% | 30% | -4.04 | 0.39 | 28 | 14 | -5.79 | 11.39 | -0.2 | -2.6 |
| M136 Short/Intermediate-term Low (Larry Williams) | DATA BELUM CUKUP | 473 | 0 |  | 24% |  | 112.90 | 343 | 218 | -10.26 | 3.43 |  |  |
| M125 2-Bar Breakout | DATA BELUM CUKUP | 498 | 0 |  | 30% |  | 166.86 | 443 | 216 | -9.98 | 4.28 |  |  |
| M80 Radge Saluran Purata Bergerak (MAC) | DATA BELUM CUKUP | 396 | 0 |  | 36% |  | 8.91 | 66 | 180 | -8.85 | 4.17 |  |  |
| M79 Radge: 20% Flipper | DATA BELUM CUKUP | 360 | 0 |  | 40% |  | 6.25 | 60 | 171 | -10.40 | 3.67 |  |  |
| M93 Bollinger Kaedah II: %b + MFI | DATA BELUM CUKUP | 360 | 0 |  | 36% |  | 8.20 | 62 | 171 | -7.29 | 3.71 |  |  |
| M10 EMA3 + CCI + MACD | DATA BELUM CUKUP | 223 | 0 |  | 33% |  | 4.70 | 54 | 147 | -7.27 | 8.74 |  |  |
| M81 Bensdorp Long Trend High Momentum | DATA BELUM CUKUP | 175 | 0 |  | 32% |  | 8.56 | 105 | 143 | -12.20 | 10.31 |  |  |
| M137 Livermore System | DATA BELUM CUKUP | 211 | 0 |  | 35% |  | 4.22 | 37 | 134 | -6.88 | 7.35 |  |  |
| M145 Yum-Yum Continuation | DATA BELUM CUKUP | 283 | 0 |  | 25% |  | 80.48 | 356 | 108 | -12.91 | 2.84 |  |  |
| M26 Garis Trend Undur 3 Sentuhan + Pecahan | DATA BELUM CUKUP | 136 | 0 |  | 50% |  | 5.17 | 39 | 105 | -1.67 | 0.35 |  |  |
| M39 Radge Pecahan Bollinger 100 hari | DATA BELUM CUKUP | 268 | 0 |  | 37% |  | 9.11 | 96 | 101 | -15.33 | 3.47 |  |  |
| M149 3-Step Pullback | DATA BELUM CUKUP | 238 | 0 |  | 19% |  | 59.37 | 273 | 96 | -8.10 | 3.23 |  |  |
| M29 EMA3 + RSI75 + Stokastik | DATA BELUM CUKUP | 104 | 3 | 0% | 18% | -3.79 | 3.22 | 35 | 76 | -3.54 | 4.47 |  |  |
| M134 First Kiss After Daylight (Landry) | DATA BELUM CUKUP | 108 | 6 | 17% | 34% | -5.40 | 5.41 | 35 | 72 | -6.29 | 5.75 |  |  |
| M117 Landry Pullback (high 2 bulan) | DATA BELUM CUKUP | 162 | 0 |  | 21% |  | 45.52 | 287 | 63 | -9.95 | 5.28 |  |  |
| M147 Improved Three-Bar Pullback | DATA BELUM CUKUP | 166 | 0 |  | 31% |  | 91.01 | 442 | 61 | -14.80 | -0.46 |  |  |
| M68 Kell Base n' Break | DATA BELUM CUKUP | 77 | 6 | 17% | 36% | -2.60 | 1.35 | 35 | 48 | -8.35 | 3.97 |  |  |
| M152 Spike & Ledge | DATA BELUM CUKUP | 122 | 0 |  | 52% |  | 3.20 | 36 | 43 | -8.67 | -1.14 |  |  |
| M59 Anjakan Julat RSI | DATA BELUM CUKUP | 67 | 0 |  | 34% |  | 3.10 | 37 | 35 | -9.99 | 4.29 |  |  |
| M05 MACD Divergence + Pengesahan | DATA BELUM CUKUP | 65 | 0 |  | 35% |  | 10.85 | 108 | 33 | -10.23 | 0.85 |  |  |
| M107 Golden Cross SMA50/200 | DATA BELUM CUKUP | 64 | 0 |  | 32% |  | 15.43 | 110 | 33 | -10.66 | 0.66 |  |  |
| M142 Pecahan volum dari dasar (底部放量) | DATA BELUM CUKUP | 69 | 0 |  | 41% |  | 6.85 | 44 | 33 | -9.35 | 6.75 |  |  |
| M141 First Thrust (Landry) | DATA BELUM CUKUP | 58 | 0 |  | 39% |  | 4.05 | 37 | 25 | -12.48 | 1.01 |  |  |
| M78 Alvarez Pecahan Mingguan DTAYS | DATA BELUM CUKUP | 33 | 0 |  | 32% |  | 3.17 | 40 | 25 | -9.03 | 12.21 |  |  |
| M144 Screw Bar | DATA BELUM CUKUP | 24 | 9 | 11% | 41% | -3.85 | 7.68 | 23 | 22 | -2.35 | 3.32 |  |  |
| M126 Hidden Smash Day (beli, Larry Williams) | DATA BELUM CUKUP | 31 | 6 | 0% | 35% | -6.47 | 5.15 | 33 | 20 | -6.71 | 8.61 |  |  |
| M129 Wick Play | DATA BELUM CUKUP | 46 | 0 |  | 38% |  | 2.60 | 38 | 20 | -11.35 | 3.97 |  |  |
| M07 Qullamaggie Breakout | DATA BELUM CUKUP | 18 | 2 | 0% | 20% | -3.04 | 1.05 | 8 | 12 | -2.34 | -0.53 |  |  |
| M87 IBD Tapak Menaik | DATA BELUM CUKUP | 16 | 9 | 33% | 32% | 1.58 | 3.49 | 30 | 12 | -8.19 | 16.27 |  |  |
| M135 3rd Watch | DATA BELUM CUKUP | 19 | 1 | 0% | 39% | -6.81 | 2.05 | 35 | 11 | -15.73 | 4.52 |  |  |
| M52 Radge Weekend Trend Trader | DATA BELUM CUKUP | 19 | 9 | 0% | 37% | -13.59 | 5.19 | 37 | 9 | -13.59 | 3.98 |  |  |
| M41 FW Penyatuan Mingguan | DATA BELUM CUKUP | 35 | 0 |  | 36% |  | 15.03 | 117 | 8 | -13.37 | -2.04 |  |  |
| M130 多方炮 (dua lilin hijau mengapit satu merah) | DATA BELUM CUKUP | 24 | 0 |  | 25% |  | 92.22 | 261 | 7 | -13.96 | 1.89 |  |  |
| M96 Momo India: Ranking Sharpe 3/6/12 bulan | DATA BELUM CUKUP | 13 | 0 |  | 43% |  | 12.18 | 54 | 7 | -13.38 | 3.43 |  |  |
| M157 Consolidation Pivot Breakout (versi angka) | DATA BELUM CUKUP | 16 | 0 |  | 14% |  | 32.05 | 179 | 6 | -7.22 | 0.12 |  |  |
| M38 Darvas Kotak | DATA BELUM CUKUP | 34 | 0 |  | 49% |  | 18.79 | 210 | 5 | -18.96 | -1.84 |  |  |
| M121 High 2 bull flag (Brooks) | DATA BELUM CUKUP | 18 | 0 |  | 47% |  | 2.47 | 49 | 4 | -16.77 | 2.93 |  |  |
| M37 Weinstein Peringkat 2 | DATA BELUM CUKUP | 9 | 0 |  | 41% |  | 5.49 | 42 | 4 | -6.78 | -0.57 |  |  |
| M45 High 52 Minggu (George & Hwang) | DATA BELUM CUKUP | 12 | 0 |  | 32% |  | 12.81 | 61 | 4 | -9.63 | 2.80 |  |  |
| M64 O'Neil Tiga Minggu Ketat | DATA BELUM CUKUP | 6 | 3 | 33% | 34% | 5.46 | 1.68 | 31 | 3 | -5.14 | 13.64 |  |  |
| M138 直升机空中加油 (Helikopter isi minyak di udara) | DATA BELUM CUKUP | 26 | 0 |  | 45% |  | 4.60 | 46 | 1 | -9.77 | -1.32 |  |  |
| M51 O'Neil Cawan & Pemegang | DATA BELUM CUKUP | 4 | 0 |  | 39% |  | 3.12 | 35 | 1 | -7.27 | 7.07 |  |  |
| M56 Gray & Vogel Momentum Lancar (FIP) | DATA BELUM CUKUP | 4 | 0 |  | 43% |  | 19.93 | 72 | 1 | -20.00 | -3.11 |  |  |
| M104 High Tight Flag / Power Play | DATA BELUM CUKUP | 3 | 0 |  | 35% |  | 5.62 | 33 | 0 |  | 15.44 |  |  |
| M24 Rotasi Momentum ROC12 + SMA200 | DATA BELUM CUKUP | 1 | 0 |  | 54% |  | 28.88 | 65 | 0 |  | 1.30 |  |  |
| M94 Pecutan Momentum (Chen, Yu & Wang) | DATA BELUM CUKUP | 23 | 0 |  | 63% |  | 24.04 | 121 | 0 |  | -0.65 |  |  |
| M73 ADX(5) > 40 + Julat Terkecil 6 Hari | SELARI | 553 | 464 | 61% | 63% | -0.27 | 0.18 | 5 | 513 | -0.02 | -2.71 | -1.1 | -1.6 |
| M18 EMA9/21 Pullback | SELARI | 479 | 394 | 23% | 26% | -0.28 | 0.40 | 7 | 441 | -1.03 | 7.83 | -1.2 | -1.8 |
| N28X36  | SELARI | 438 | 289 | 39% |  | -1.27 |  |  | 384 | -1.57 | 4.98 |  |  |
| N28X16  | SELARI | 431 | 283 | 36% |  | -0.96 |  |  | 379 | -1.53 | 6.01 |  |  |
| N74X16  | SELARI | 410 | 270 | 44% |  | -0.58 |  |  | 369 | -1.23 | 8.72 |  |  |
| N08X36  | SELARI | 455 | 301 | 27% |  | -1.34 |  |  | 368 | -2.74 | 7.55 |  |  |
| N08X16  | SELARI | 467 | 302 | 34% |  | -0.57 |  |  | 365 | -2.15 | 6.34 |  |  |
| M35 Pocket Pivot Morales & Kacher | SELARI | 382 | 319 | 24% | 28% | -0.30 | 0.29 | 9 | 344 | -0.81 | 4.78 | -1.6 | -1.4 |
| N41X16  | SELARI | 445 | 291 | 39% |  | -0.76 |  |  | 312 | -2.54 | 4.78 |  |  |
| N56X16  | SELARI | 428 | 286 | 33% |  | -1.10 |  |  | 309 | -2.97 | 5.55 |  |  |
| N56X36  | SELARI | 426 | 284 | 29% |  | -1.61 |  |  | 307 | -3.78 | 6.58 |  |  |
| N41X36  | SELARI | 443 | 289 | 29% |  | -0.86 |  |  | 306 | -3.55 | 6.21 |  |  |
| N76X16  | SELARI | 410 | 270 | 38% |  | -0.28 |  |  | 306 | -2.02 | 4.89 |  |  |
| N113X16  | SELARI | 392 | 255 | 42% |  | -0.53 |  |  | 305 | -1.93 | 4.75 |  |  |
| N113X36  | SELARI | 391 | 255 | 39% |  | -0.39 |  |  | 305 | -2.27 | 5.55 |  |  |
| N29X16  | SELARI | 438 | 286 | 34% |  | -1.33 |  |  | 300 | -3.37 | 4.38 |  |  |
| N24X36  | SELARI | 420 | 280 | 33% |  | -1.45 |  |  | 287 | -3.97 | 5.79 |  |  |
| N75X17  | SELARI | 409 | 269 | 42% |  | -2.18 |  |  | 279 | 0.86 | -6.10 |  |  |
| N45X16  | SELARI | 415 | 275 | 36% |  | -0.29 |  |  | 276 | -2.94 | 4.94 |  |  |
| N56X17  | SELARI | 424 | 284 | 37% |  | -1.33 |  |  | 271 | -2.16 | 1.22 |  |  |
| N48X36  | SELARI | 346 | 230 | 40% |  | -0.56 |  |  | 264 | -1.75 | 3.51 |  |  |
| N54X36  | SELARI | 425 | 280 | 25% |  | -1.72 |  |  | 263 | -5.33 | 6.10 |  |  |
| M82 Arthur Hill Rotasi Sasaran 10% | SELARI | 534 | 10 | 60% | 61% | 1.86 | 1.84 | 38 | 258 | -1.30 | -2.88 | -0.1 | 0.0 |
| N76X36  | SELARI | 410 | 270 | 21% |  | -1.40 |  |  | 247 | -5.16 | 5.20 |  |  |
| N36X16  | SELARI | 389 | 259 | 34% |  | -1.43 |  |  | 245 | -3.76 | 3.95 |  |  |
| N45X36  | SELARI | 414 | 273 | 33% |  | -1.16 |  |  | 245 | -5.26 | 5.89 |  |  |
| N29X36  | SELARI | 429 | 285 | 24% |  | -1.62 |  |  | 241 | -6.39 | 5.23 |  |  |
| N42X36  | SELARI | 315 | 229 | 39% |  | -0.88 |  |  | 239 | -2.68 | 6.03 |  |  |
| N36X36  | SELARI | 388 | 259 | 32% |  | -1.31 |  |  | 237 | -4.42 | 4.69 |  |  |
| N27X16  | SELARI | 409 | 269 | 34% |  | -0.92 |  |  | 235 | -3.22 | 2.85 |  |  |
| N24X17  | SELARI | 386 | 280 | 36% |  | -1.79 |  |  | 233 | -2.44 | 0.61 |  |  |
| N42X16  | SELARI | 318 | 232 | 41% |  | -1.00 |  |  | 232 | -2.61 | 4.57 |  |  |
| N47X16  | SELARI | 395 | 260 | 31% |  | -1.55 |  |  | 228 | -4.73 | 4.23 |  |  |
| N28X14  | SELARI | 422 | 282 | 39% |  | -1.84 |  |  | 226 | 0.16 | -3.13 |  |  |
| N09X36  | SELARI | 370 | 255 | 24% |  | -1.93 |  |  | 224 | -5.11 | 4.78 |  |  |
| N75X14  | SELARI | 409 | 269 | 49% |  | -1.64 |  |  | 222 | 4.26 | -6.78 |  |  |
| N36X14  | SELARI | 389 | 260 | 34% |  | -1.64 |  |  | 217 | -1.84 | -0.76 |  |  |
| N43X36  | SELARI | 370 | 256 | 23% |  | -2.23 |  |  | 216 | -5.72 | 4.12 |  |  |
| N47X36  | SELARI | 394 | 260 | 27% |  | -1.99 |  |  | 204 | -6.21 | 3.96 |  |  |
| N25X36  | SELARI | 335 | 273 | 32% |  | -1.83 |  |  | 203 | -5.61 | 4.86 |  |  |
| N42X17  | SELARI | 314 | 230 | 43% |  | -1.43 |  |  | 203 | 0.07 | -2.84 |  |  |
| N53X36  | SELARI | 321 | 268 | 32% |  | -2.02 |  |  | 199 | -5.48 | 4.77 |  |  |
| N27X36  | SELARI | 410 | 270 | 33% |  | -1.17 |  |  | 186 | -6.32 | 3.72 |  |  |
| N68X16  | SELARI | 300 | 201 | 31% |  | -1.31 |  |  | 185 | -4.12 | 3.75 |  |  |
| M54 IBD Power Trend | SELARI | 271 | 26 | 27% | 30% | -0.85 | 3.37 | 37 | 184 | -6.24 | 6.49 | -0.3 | -1.5 |
| N40X16  | SELARI | 316 | 203 | 39% |  | -0.77 |  |  | 182 | -3.00 | 3.02 |  |  |
| N68X36  | SELARI | 296 | 200 | 28% |  | -1.84 |  |  | 180 | -5.10 | 3.78 |  |  |
| N24X16  | SELARI | 372 | 280 | 28% |  | -1.48 |  |  | 174 | -6.84 | 3.73 |  |  |
| N25X17  | SELARI | 305 | 261 | 37% |  | -2.04 |  |  | 171 | -3.23 | 0.17 |  |  |
| N54X16  | SELARI | 434 | 288 | 28% |  | -1.51 |  |  | 170 | -7.78 | 3.41 |  |  |
| N28X17  | SELARI | 422 | 282 | 34% |  | -2.23 |  |  | 169 | -1.81 | -1.97 |  |  |
| N42X14  | SELARI | 304 | 223 | 48% |  | -0.22 |  |  | 168 | 1.43 | -2.49 |  |  |
| N07X16  | SELARI | 325 | 218 | 31% |  | -2.59 |  |  | 165 | -6.23 | 2.74 |  |  |
| N07X36  | SELARI | 321 | 217 | 27% |  | -2.51 |  |  | 162 | -6.88 | 3.38 |  |  |
| N53X17  | SELARI | 287 | 253 | 37% |  | -2.33 |  |  | 161 | -3.55 | 0.19 |  |  |
| N53X16  | SELARI | 291 | 259 | 29% |  | -1.91 |  |  | 156 | -6.87 | 4.48 |  |  |
| N25X16  | SELARI | 307 | 265 | 30% |  | -1.67 |  |  | 154 | -6.96 | 4.24 |  |  |
| N22X36  | SELARI | 302 | 208 | 33% |  | -1.49 |  |  | 150 | -7.39 | 4.11 |  |  |
| N22X14  | SELARI | 306 | 209 | 29% |  | -1.12 |  |  | 147 | -3.88 | 0.64 |  |  |
| N33X14  | SELARI | 290 | 206 | 33% |  | -0.90 |  |  | 144 | -3.41 | 1.33 |  |  |
| N22X16  | SELARI | 301 | 208 | 37% |  | -1.60 |  |  | 140 | -7.08 | 3.31 |  |  |
| N40X36  | SELARI | 281 | 177 | 27% |  | -2.03 |  |  | 130 | -6.59 | 2.93 |  |  |
| N38X36  | SELARI | 233 | 131 | 20% |  | -3.57 |  |  | 126 | -6.40 | 1.93 |  |  |
| N33X16  | SELARI | 281 | 206 | 34% |  | -2.25 |  |  | 121 | -8.62 | 3.08 |  |  |
| M23 Breitstein Kapitulasi + Kesinambungan | SELARI | 130 | 114 | 24% | 22% | -0.25 | 0.55 | 10 | 117 | -1.02 | 7.53 | 0.4 | -1.2 |
| N33X36  | SELARI | 281 | 202 | 36% |  | -1.87 |  |  | 116 | -9.00 | 3.49 |  |  |
| M88 O'Neil Shakeout +3 | SELARI | 165 | 13 | 38% | 32% | 3.35 | 5.56 | 32 | 114 | -7.63 | 9.85 | 0.5 | -0.4 |
| M27 Price Action 4 Tiang | SELARI | 119 | 65 | 31% | 35% | -0.22 | 0.36 | 7 | 100 | -0.58 | -0.24 | -0.8 | -0.6 |
| N202X36  | SELARI | 174 | 111 | 29% |  | 0.13 |  |  | 91 | -4.49 | 4.81 |  |  |
| M06 Minervini VCP Breakout | SELARI | 128 | 50 | 30% | 33% | -0.74 | 2.49 | 29 | 90 | -7.20 | 7.40 | -0.5 | -1.8 |
| M133 Bull Hook (Crabel) | SELARI | 99 | 67 | 36% | 41% | -0.80 | 0.68 | 10 | 88 | -0.89 | -0.10 | -0.9 | -1.7 |
| N31X36  | SELARI | 210 | 169 | 35% |  | -2.47 |  |  | 79 | -10.69 | 3.03 |  |  |
| N37X17  | SELARI | 119 | 102 | 44% |  | 0.43 |  |  | 79 | -1.61 | 2.51 |  |  |
| M48 Cooper 1-2-3-4 | SELARI | 105 | 17 | 41% | 34% | 4.70 | 2.79 | 30 | 76 | -6.15 | 10.97 | 0.6 | 0.3 |
| N57X16  | SELARI | 149 | 108 | 21% |  | -4.66 |  |  | 71 | -8.43 | 1.70 |  |  |
| N35X36  | SELARI | 155 | 132 | 33% |  | -1.99 |  |  | 69 | -9.81 | 4.78 |  |  |
| N37X16  | SELARI | 116 | 100 | 40% |  | -0.84 |  |  | 68 | -5.94 | 5.60 |  |  |
| N37X36  | SELARI | 117 | 101 | 37% |  | -0.28 |  |  | 67 | -5.91 | 6.47 |  |  |
| N57X36  | SELARI | 147 | 107 | 24% |  | -4.22 |  |  | 65 | -9.69 | 2.73 |  |  |
| M100 Bulkowski Segi Empat & Segi Tiga Menaik | SELARI | 85 | 45 | 47% | 46% | -1.32 | 1.32 | 29 | 62 | -1.28 | -1.16 | 0.0 | -1.9 |
| N37X14  | SELARI | 114 | 98 | 38% |  | -0.36 |  |  | 62 | -1.40 | -0.83 |  |  |
| N50X17  | SELARI | 99 | 77 | 44% |  | -0.74 |  |  | 60 | -1.07 | 1.04 |  |  |
| N80X36  | SELARI | 139 | 117 | 36% |  | -2.05 |  |  | 60 | -10.01 | 4.55 |  |  |
| N50X14  | SELARI | 99 | 77 | 48% |  | -0.02 |  |  | 59 | 1.45 | -1.43 |  |  |
| N39X36  | SELARI | 132 | 74 | 32% |  | -3.02 |  |  | 51 | -8.79 | 2.09 |  |  |
| N64X17  | SELARI | 85 | 72 | 49% |  | -0.17 |  |  | 50 | -1.46 | -0.07 |  |  |
| N06X36  | SELARI | 77 | 56 | 5% |  | -5.02 |  |  | 48 | -6.29 | -0.69 |  |  |
| N201X36  | SELARI | 152 | 68 | 28% |  | -2.60 |  |  | 46 | -7.39 | 1.18 |  |  |
| M101 Bulkowski: Tiga lembah menaik | SELARI | 65 | 30 | 37% | 35% | -0.74 | 3.46 | 33 | 44 | -7.89 | 12.16 | 0.2 | -1.6 |
| N124X36  | SELARI | 77 | 70 | 37% |  | 0.25 |  |  | 41 | -7.31 | 8.33 |  |  |
| N119X13  | SELARI | 408 | 268 | 37% |  | -2.61 |  |  | 39 | 14.20 | -3.29 |  |  |
| N64X36  | SELARI | 84 | 72 | 44% |  | 0.04 |  |  | 39 | -6.90 | 5.07 |  |  |
| N64X16  | SELARI | 84 | 72 | 43% |  | -0.95 |  |  | 38 | -7.21 | 3.36 |  |  |
| N51X36  | SELARI | 69 | 47 | 32% |  | -2.59 |  |  | 37 | -6.02 | 2.44 |  |  |
| N64X14  | SELARI | 83 | 71 | 44% |  | -0.24 |  |  | 37 | -1.43 | -0.82 |  |  |
| M46 Jurang Naik Boleh Beli (Buyable Gap Up) | SELARI | 42 | 33 | 18% | 23% | -0.47 | 2.81 | 22 | 33 | -4.12 | 12.67 | -0.6 | -1.6 |
| N66X36  | SELARI | 85 | 73 | 44% |  | -1.50 |  |  | 32 | -13.29 | 6.27 |  |  |
| N51X16  | SELARI | 65 | 44 | 32% |  | -3.09 |  |  | 30 | -7.18 | 1.48 |  |  |
| N16X13  | SELARI | 375 | 253 | 36% |  | -2.31 |  |  | 18 | 26.09 | -3.14 |  |  |
| N203X36  | SELARI | 73 | 32 | 38% |  | -2.69 |  |  | 18 | -11.10 | 1.16 |  |  |
| N65X14  | SELARI | 41 | 37 | 35% |  | -1.34 |  |  | 17 | -4.02 | 0.51 |  |  |
| N204X36  | SELARI | 37 | 23 | 43% |  | 4.82 |  |  | 16 | -5.45 | 7.74 |  |  |
| N65X36  | SELARI | 41 | 37 | 43% |  | -0.84 |  |  | 13 | -14.90 | 5.57 |  |  |
| N75X13  | SELARI | 406 | 269 | 32% |  | -3.21 |  |  | 10 | 34.88 | -3.42 |  |  |
| N55X13  | SELARI | 284 | 202 | 37% |  | -2.83 |  |  | 9 | 16.71 | -2.97 |  |  |
| N73X13  | SELARI | 311 | 227 | 34% |  | -3.66 |  |  | 9 | 27.72 | -3.47 |  |  |
| N19X13  | SELARI | 183 | 128 | 40% |  | -1.04 |  |  | 8 | 39.38 | -1.67 |  |  |
| N119X15  | SELARI | 407 | 267 | 35% |  | -2.49 |  |  | 1 | 2.28 | -1.65 |  |  |
| N16X15  | SELARI | 375 | 253 | 36% |  | -2.06 |  |  | 1 | 10.32 | -1.58 |  |  |
| N42X15  | SELARI | 285 | 212 | 40% |  | -0.45 |  |  | 1 | 0.13 | -0.45 |  |  |
| N75X15  | SELARI | 406 | 269 | 32% |  | -2.99 |  |  | 1 | 0.51 | -2.34 |  |  |
| N124X15  | SELARI | 74 | 67 | 52% |  | 3.61 |  |  | 0 |  | 2.83 |  |  |

Nota: lajur "Tutup (awal)" dan "Purata tutup" ialah maklumat sahaja (berat sebelah ke arah kena henti), tidak dipakai dalam ujian.
