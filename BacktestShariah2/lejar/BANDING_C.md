# Banding Papertrade C dengan Lejar Penuh (fasa 1)

Dijana oleh `standard/lejar.py banding`. Lejar bermula 2026-10-15; sesi terakhir 2026-12-23. Kunci: kaedah + saham + tarikh_isyarat. Beza dijangka: sumber harga (C: Moomoo; lejar: yfinance), had 10 sekaedah dan keutamaan 431 dalam C (lejar membeli semua isyarat).

- Posisi C (isyarat >= 2026-10-15): 50151; ada dalam lejar: 32847; tiada: 17304 {'isyarat ada, dipegang lejar': 16355, 'tiada isyarat dalam lejar': 149, 'isyarat batal pada buka (peraturan kaedah)': 9, 'isyarat ada, belum diproses': 784, 'saham tidak cair': 7}
- Posisi lejar: 126442 (C hanya 50151; lejar 2.5×)
- Harga beli berbeza > 0.5%: 228 daripada 32847
- Status keluar sama: 32823 daripada 32847; berbeza: 24

## Harga beli berbeza > 0.5%

- M39 TRMD 2026-10-29: C 42.76 / lejar 41.1862 (+3.82%)
- M66 GNK 2026-10-29: C 26.25 / lejar 25.1956 (+4.18%)
- M70 DHT 2026-10-29: C 24.91 / lejar 23.2362 (+7.20%)
- M99 GNK 2026-10-29: C 26.25 / lejar 25.1956 (+4.18%)
- M100 SPOK 2026-10-29: C 11.8 / lejar 11.4811 (+2.78%)
- M115 ARLP 2026-10-29: C 27.0 / lejar 26.3428 (+2.49%)
- M122 GNK 2026-10-29: C 26.25 / lejar 25.1956 (+4.18%)
- M123 GNK 2026-10-29: C 26.25 / lejar 25.1956 (+4.18%)
- M01 PLPC 2026-10-30: C 301.87 / lejar 300.01 (+0.62%)
- M08 INTA 2026-10-30: C 41.78 / lejar 42.03 (-0.59%)
- M20 CF 2026-10-30: C 118.55 / lejar 120.78 (-1.85%)
- M20 PAYX 2026-10-30: C 112.02 / lejar 112.71 (-0.61%)
- M25 TS 2026-10-30: C 59.6 / lejar 58.3181 (+2.20%)
- M25 HQY 2026-10-30: C 104.08 / lejar 102.85 (+1.20%)
- M26 CF 2026-10-30: C 118.55 / lejar 120.78 (-1.85%)
- M28 ZBRA 2026-10-30: C 366.23 / lejar 363.12 (+0.86%)
- M41 CAI 2026-10-30: C 34.76 / lejar 34.945 (-0.53%)
- M49 INTA 2026-10-30: C 41.78 / lejar 42.03 (-0.59%)
- M66 INTA 2026-10-30: C 41.78 / lejar 42.03 (-0.59%)
- M73 CRM 2026-10-30: C 231.34 / lejar 229.75 (+0.69%)
- M77 INTA 2026-10-30: C 41.78 / lejar 42.03 (-0.59%)
- M79 HOFT 2026-10-30: C 14.314 / lejar 14.4 (-0.60%)
- M80 LFST 2026-10-30: C 13.6 / lejar 13.5 (+0.74%)
- M92 INTA 2026-10-30: C 41.78 / lejar 42.03 (-0.59%)
- M93 QLYS 2026-10-30: C 222.77 / lejar 224.15 (-0.62%)
- M94 LFST 2026-10-30: C 13.6 / lejar 13.5 (+0.74%)
- M96 TRMD 2026-10-30: C 42.01 / lejar 40.4638 (+3.82%)
- M96 INSW 2026-10-30: C 110.02 / lejar 104.967 (+4.81%)
- M106 INTA 2026-10-30: C 41.78 / lejar 42.03 (-0.59%)
- M107 PPIH 2026-10-30: C 30.0 / lejar 29.54 (+1.56%)
- M118 HOFT 2026-10-30: C 14.314 / lejar 14.4 (-0.60%)
- M147 CF 2026-10-30: C 118.55 / lejar 120.78 (-1.85%)
- N50X17 MPWR 2026-10-30: C 1239.66 / lejar 1231.18 (+0.69%)
- N56X17 LFST 2026-10-30: C 13.6 / lejar 13.5 (+0.74%)
- N50X14 MPWR 2026-10-30: C 1239.66 / lejar 1231.18 (+0.69%)
- N42X36 MPWR 2026-10-30: C 1239.66 / lejar 1231.18 (+0.69%)
- N09X36 CF 2026-10-30: C 118.55 / lejar 120.78 (-1.85%)
- N113X36 CF 2026-10-30: C 118.55 / lejar 120.78 (-1.85%)
- N42X16 MPWR 2026-10-30: C 1239.66 / lejar 1231.18 (+0.69%)
- N42X17 MPWR 2026-10-30: C 1239.66 / lejar 1231.18 (+0.69%)
- N56X36 LFST 2026-10-30: C 13.6 / lejar 13.5 (+0.74%)
- N113X16 CF 2026-10-30: C 118.55 / lejar 120.78 (-1.85%)
- N75X14 AUGO 2026-10-30: C 67.62 / lejar 68.005 (-0.57%)
- N24X16 LFST 2026-10-30: C 13.6 / lejar 13.5 (+0.74%)
- N57X16 LFST 2026-10-30: C 13.6 / lejar 13.5 (+0.74%)
- N42X14 MPWR 2026-10-30: C 1239.66 / lejar 1231.18 (+0.69%)
- N55X13 TEAM 2026-10-30: C 190.178 / lejar 193.73 (-1.83%)
- N73X13 AUGO 2026-10-30: C 67.62 / lejar 68.005 (-0.57%)
- N75X13 AUGO 2026-10-30: C 67.62 / lejar 68.005 (-0.57%)
- N56X16 LFST 2026-10-30: C 13.6 / lejar 13.5 (+0.74%)
- N07X16 LFST 2026-10-30: C 13.6 / lejar 13.5 (+0.74%)
- N07X16 TRMD 2026-10-30: C 42.01 / lejar 40.4638 (+3.82%)
- N75X15 AUGO 2026-10-30: C 67.62 / lejar 68.005 (-0.57%)
- N57X36 LFST 2026-10-30: C 13.6 / lejar 13.5 (+0.74%)
- N06X36 PPIH 2026-10-30: C 30.0 / lejar 29.54 (+1.56%)
- N24X17 LFST 2026-10-30: C 13.6 / lejar 13.5 (+0.74%)
- N42X15 MPWR 2026-10-30: C 1239.66 / lejar 1231.18 (+0.69%)
- N24X36 LFST 2026-10-30: C 13.6 / lejar 13.5 (+0.74%)
- N75X17 AUGO 2026-10-30: C 67.62 / lejar 68.005 (-0.57%)
- N07X36 LFST 2026-10-30: C 13.6 / lejar 13.5 (+0.74%)

## Status keluar berbeza

- N07X16 TRMD 2026-10-30: C keluar 2026-11-05 / lejar keluar 2026-11-06 isyarat keluar
- M156 TRMD 2026-11-02: C keluar 2026-11-05 / lejar keluar 2026-11-10 henti
- M59 NRP 2026-11-03: C terbuka / lejar keluar 2026-11-20 henti
- M117 NRP 2026-11-03: C terbuka / lejar keluar 2026-11-20 henti
- N36X16 TRMD 2026-11-03: C keluar 2026-11-05 / lejar keluar 2026-11-06 isyarat keluar
- M73 SPOK 2026-11-04: C keluar 2026-11-10 / lejar keluar 2026-11-24 isyarat keluar
- M92 TS 2026-11-05: C keluar 2026-11-18 / lejar keluar 2026-11-17 isyarat keluar
- M49 TS 2026-11-06: C keluar 2026-11-18 / lejar keluar 2026-11-10 henti
- M124 TS 2026-11-09: C keluar 2026-11-20 / lejar keluar 2026-11-23 isyarat keluar
- M82 INGM 2026-11-11: C keluar 2026-12-04 / lejar keluar 2026-12-03 isyarat keluar
- N50X17 JBSS 2026-11-16: C keluar 2026-11-25 / lejar keluar 2026-12-08 isyarat keluar
- M106 JBSS 2026-11-17: C keluar 2026-11-27 / lejar keluar 2026-12-17 isyarat keluar
- M19 PBR 2026-11-27: C terbuka / lejar keluar 2026-12-15 henti
- M34 INSW 2026-12-07: C keluar 2026-12-14 / lejar keluar 2026-12-11 henti
- M79 INSW 2026-12-07: C terbuka / lejar keluar 2026-12-14 henti
- M92 INSW 2026-12-07: C keluar 2026-12-14 / lejar keluar 2026-12-11 henti
- M111 INSW 2026-12-07: C keluar 2026-12-15 / lejar keluar 2026-12-11 henti
- M136 PBR 2026-12-07: C terbuka / lejar keluar 2026-12-15 henti
- N36X14 SHEL 2026-12-08: C terbuka / lejar keluar 2026-12-23 isyarat keluar
- M12 NRP 2026-12-14: C keluar 2026-12-17 / lejar keluar 2026-12-16 henti
- M82 SSL 2026-10-23: C keluar 2026-12-08 / lejar keluar 2026-12-07 isyarat keluar
- M13 SBH 2026-10-15: C keluar 2026-10-19 / lejar keluar 2026-10-20 henti
- M18 MHK 2026-10-27: C keluar 2026-11-05 / lejar keluar 2026-11-02 sasaran
- M01 JBSS 2026-10-29: C keluar 2026-11-20 / lejar keluar 2026-11-17 sasaran
