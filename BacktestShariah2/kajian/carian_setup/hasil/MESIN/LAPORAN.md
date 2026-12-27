# Mesin carian setup — papan terkumpul (backtest; BUKAN bukti)

> **Status keputusan (kad skor, harga 2026-12-24):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 125 · GAGAL 104 · NEGATIF 0. Rejim QQQ ON sejak 2026-12-24. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Dijana `kajian/carian_setup/cs_mesin.py` (workflow `mesin_carian.yml`). Peraturan dikunci dalam `kajian/SPEC_CARIAN_SETUP.md` pindaan 14 Nov 2026 (n)(c). **Jangan sunting secara manual; `papan.csv` tambah-sahaja.**

- Larian setakat ini: **14** (terakhir 2026-12-27); varian berskor terkumpul: **5,807** (1,702 kaedah M, 4,105 keluarga indikator).
- Skor A > 0: 5,107. Dinilai pada saham tidak dilihat (15 terbaik setiap larian): 210; mengatasi rawak dalam K1, K2 DAN K3 dengan belian ≥ 300: **173**.
- Skor A = min dua era carian bagi [kelebihan kadar "naik lagi" atas saham rawak hari sama − 2 ralat piawai]. Semakin banyak varian dicuba, semakin melambung skor A terbaik; lajur B yang dibaca.

## 30 teratas ikut skor A (maks 2 setiap induk)

| # | Larian | Pencetus | Prasyarat | Penapis saham | Skor A (mata) | Belian B | Naik lagi B % (rawak) | Kelebihan K1 / K2 / K3 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | `M50.1001` kaedah M50 (varian rawak) | QA08+QF01 | F08 RSI14 > 50 DAN F20 >= 30% di bawah puncak 52 minggu | +8.4 | 421 | 17.8 (10.5) | +11.2 / +3.2 / +8.7 |
| 2 | 1 | `K09.r1_5` MACD(13,28,6) silang naik bawah sifar | QC03+QF01 | F06 MA50 naik (lawan 20 bar lalu) DAN F08 RSI14 > 50 | +8.2 | 300 | 13.3 (6.6) | +5.1 / +8.9 / +8.7 |
| 3 | 7 | `K07.r7_8` tutup silang atas sma85 | QH01+QF01 | F05 MA50 > MA200 DAN F06 MA50 naik (lawan 20 bar lalu) | +7.8 | 268 | 14.6 (6.5) | +10.0 / +8.1 / +1.9 |
| 4 | 5 | `M50.1005` kaedah M50 (varian rawak) | QA08+QF01 | F02 tutup > MA50 DAN F20 >= 30% di bawah puncak 52 minggu | +7.8 | 322 | 16.8 (9.9) | +10.1 / +0.9 / +12.6 |
| 5 | 1 | `K13.r1_8` Stochastic(14) silang naik dari bawah 37 | QH08+QF01 | F17 RS >= 90 DAN F18 dalam 15% dari puncak 52 minggu | +7.5 | 344 | 16.9 (7.2) | +11.8 / +4.8 / +14.3 |
| 6 | 9 | `K19.r9_12` pecah atas Keltner(35, 1.2) | QG03+QF01 | F15 Supertrend naik DAN F17 RS >= 90 | +7.3 | 346 | 13.6 (9.8) | +4.6 / +3.7 / +0.9 |
| 7 | 5 | `K19.r5_8` pecah atas Keltner(29, 1.0) | QG03+QF01 | F15 Supertrend naik DAN F17 RS >= 90 | +7.3 | 375 | 14.1 (9.8) | +5.8 / +4.1 / -0.5 |
| 8 | 4 | `K11.r4_2` Supertrend(22, 1.6) bertukar naik | QA01+QF01 | F17 RS >= 90 DAN F18 dalam 15% dari puncak 52 minggu | +7.1 | 327 | 10.4 (7.2) | +3.7 / +2.1 / +4.0 |
| 9 | 12 | `K23.r12_8` RS silang atas 90 | QB03+QF01 | F06 MA50 naik (lawan 20 bar lalu) DAN F07 templat trend Minervini | +7.0 | 475 | 11.4 (6.1) | +6.0 / +4.8 / +2.7 |
| 10 | 3 | `M111.1003` kaedah M111 (varian rawak) | QA05+QF01 | F17 RS >= 90 DAN F30 hari naik (tutup > buka) | +7.0 | 394 | 12.2 (7.5) | +4.7 / +3.6 / +8.0 |
| 11 | 10 | `M159.1010` kaedah M159 (varian rawak) | QH02+QF01 | F14 ADX < 20 DAN F30 hari naik (tutup > buka) | +6.9 | 637 | 11.0 (5.2) | +5.4 / +8.8 / -3.8 |
| 12 | 13 | `K11.r13_5` Supertrend(23, 1.5) bertukar naik | QH08+QF01 | F17 RS >= 90 DAN F18 dalam 15% dari puncak 52 minggu | +6.9 | 390 | 10.0 (7.2) | +2.6 / +2.6 / +4.0 |
| 13 | 11 | `M20.1011` kaedah M20 (varian rawak) | QA11+QF01 | F16 RS >= 70 DAN F18 dalam 15% dari puncak 52 minggu | +6.9 | 436 | 12.4 (8.2) | +6.1 / +3.9 / -1.6 |
| 14 | 2 | `K13.r2_10` Stochastic(12) silang naik dari bawah 39 | QA01+QF01 | F17 RS >= 90 DAN F18 dalam 15% dari puncak 52 minggu | +6.9 | 395 | 14.9 (6.9) | +10.5 / +1.7 / +11.9 |
| 15 | 8 | `M20.1008` kaedah M20 (varian rawak) | QA05+QF01 | F20 >= 30% di bawah puncak 52 minggu DAN F30 hari naik (tutup > buka) | +6.8 | 379 | 17.2 (10.3) | +4.6 / +7.5 / +8.5 |
| 16 | 9 | `M124.1009` kaedah M124 (varian rawak) | QH07+QF01 | F11 MACD > isyarat DAN F22 volum 10 hari > volum 50 hari | +6.8 | 342 | 14.0 (7.1) | +10.8 / +2.3 / -6.4 |
| 17 | 13 | `M02.1013` kaedah M02 (varian rawak) | QC03+QF01 | F08 RSI14 > 50 | +6.8 | 336 | 14.0 (6.8) | +6.7 / +6.8 / +13.1 |
| 18 | 9 | `K09.r9_5` MACD(11,29,3) silang naik | QC05+QF01 | F14 ADX < 20 DAN F20 >= 30% di bawah puncak 52 minggu | +6.8 | 755 | 15.0 (9.1) | +7.4 / +5.4 / +4.2 |
| 19 | 3 | `K02.r3_3` RSI(5) silang atas 56 | QA05+QF01 | F06 MA50 naik (lawan 20 bar lalu) DAN F20 >= 30% di bawah puncak 52 minggu | +6.7 | 498 | 13.9 (9.5) | +6.7 / +3.5 / +3.2 |
| 20 | 3 | `K05.r3_7` tutup silang atas jalur atas BB(10, 1.9) | QC03+QF01 | F17 RS >= 90 DAN F29 tutup dalam 25% teratas julat hari | +6.7 | 371 | 10.5 (7.3) | +0.7 / +5.1 / +11.4 |
| 21 | 12 | `K08.r12_5` ema6 silang atas ema23 | QA11+QF01 | F05 MA50 > MA200 DAN F30 hari naik (tutup > buka) | +6.7 | 779 | 13.1 (7.5) | +7.3 / +4.0 / +3.9 |
| 22 | 13 | `K17.r13_7` undur ke ema53 yang naik (tol 1.0%) + atas MA200 | QH09+QF01 | F16 RS >= 70 DAN F18 dalam 15% dari puncak 52 minggu | +6.7 | 1,967 | 12.7 (6.3) | +7.1 / +4.6 / +6.4 |
| 23 | 9 | `K17.r9_5` undur ke ema9 yang naik (tol 2.3%) + atas MA200 | QH02+QF01 | F15 Supertrend naik DAN F18 dalam 15% dari puncak 52 minggu | +6.6 | 1,396 | 11.2 (4.2) | +6.9 / +6.8 / +23.2 |
| 24 | 5 | `K18.r5_6` jatuh >= 6% dalam 25 hari | QC05+QF01 | F12 MACD > 0 DAN F14 ADX < 20 | +6.6 | 249 | 12.4 (9.3) | +7.9 / -1.1 / +0.8 |
| 25 | 5 | `K08.r5_6` ema10 silang atas ema38 | QA02+QF01 | F03 tutup > MA200 DAN F22 volum 10 hari > volum 50 hari | +6.6 | 441 | 14.7 (7.4) | +7.0 / +7.0 / +10.6 |
| 26 | 4 | `K24.r4_3` bar pembalikan (buka <= 13%, tutup >= 79% julat) | QC05+QF01 | F17 RS >= 90 DAN F18 dalam 15% dari puncak 52 minggu | +6.6 | 851 | 11.2 (6.5) | +4.3 / +5.7 / +3.7 |
| 27 | 5 | `M125.1005` kaedah M125 (varian rawak) | QH02+QF01 | F11 MACD > isyarat DAN F29 tutup dalam 25% teratas julat hari | +6.6 | 843 | 12.9 (5.1) | +7.8 / +8.8 / -3.8 |
| 28 | 12 | `M125.1012` kaedah M125 (varian rawak) | QH02+QF01 | F11 MACD > isyarat DAN F29 tutup dalam 25% teratas julat hari | +6.6 | 843 | 12.9 (5.1) | +7.8 / +8.8 / -3.8 |
| 29 | 3 | `K02.r3_11` RSI(3) silang atas 65 | QH02+QF01 | F11 MACD > isyarat DAN F15 Supertrend naik | +6.6 | 888 | 10.9 (5.4) | +5.3 / +5.6 / +22.2 |
| 30 | 3 | `M14.1003` kaedah M14 (varian rawak) | QC04+QF01 | F17 RS >= 90 DAN F18 dalam 15% dari puncak 52 minggu | +6.6 | 1,952 | 14.1 (6.7) | +8.4 / +6.7 / +4.0 |

## Setiap larian

| Larian | Tarikh | Varian berskor | Skor A > 0 | Skor A terbaik | Dinilai pada B | Bertahan K1–K3 |
|---|---|---|---|---|---|---|
| 1 | 2026-11-14 | 409 | 358 | +8.4 | 15 | 12 |
| 2 | 2026-11-14 | 408 | 366 | +6.9 | 15 | 14 |
| 3 | 2026-11-15 | 419 | 370 | +7.0 | 15 | 14 |
| 4 | 2026-11-15 | 418 | 374 | +7.1 | 15 | 14 |
| 5 | 2026-11-22 | 412 | 359 | +7.8 | 15 | 10 |
| 6 | 2026-11-22 | 408 | 361 | +6.6 | 15 | 14 |
| 7 | 2026-11-29 | 417 | 366 | +7.8 | 15 | 11 |
| 8 | 2026-11-29 | 414 | 367 | +6.8 | 15 | 14 |
| 9 | 2026-12-06 | 418 | 367 | +7.3 | 15 | 11 |
| 10 | 2026-12-13 | 420 | 366 | +6.9 | 15 | 10 |
| 11 | 2026-12-13 | 415 | 363 | +6.9 | 15 | 12 |
| 12 | 2026-12-20 | 419 | 368 | +7.0 | 15 | 13 |
| 13 | 2026-12-27 | 416 | 365 | +6.9 | 15 | 12 |
| 14 | 2026-12-27 | 414 | 357 | +6.9 | 15 | 12 |

Kaveat: kumpulan B sudah dilihat berkali-kali (bukan tahanan bersih); tiada saham delist; setup di sini BUKAN calon papertrade tanpa keputusan pengguna berasingan.
