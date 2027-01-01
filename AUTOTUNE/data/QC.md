# QC data AUTOTUNE

- Tarikan: 2027-01-01T11:28Z; julat bar 2009-01-02 hingga 2026-12-31
- Calon: 5334; dimuat turun (ada data, termasuk SPY/QQQ): 5334; gagal: 2
- Bar dibuang (harga <=0/NaN/high<low): 6622
- Ticker ditanda (>5 hari |pulangan|>50%, dikeluarkan): 614 (cth AACG, AASE, ABAT, ABTS, ABVC, ACB, ACCS, ACON)
- Ticker pernah dalam universe (disimpan dalam harga_*.parquet): 3209
- Ticker unik dalam universe: 3209; baris universe: 333708
- Kumpulan (ticker pernah dalam universe): A=1644, B=1565; purata sebulan A=825, B=787
- Saiz aset Release: 217 MB

Saiz universe sebulan mengikut tahun berkuat kuasa (min / median / maks):

| Tahun | min | median | maks |
|---|---|---|---|
| 2009 | 843 | 851 | 859 |
| 2010 | 871 | 936 | 981 |
| 2011 | 977 | 1060 | 1087 |
| 2012 | 1014 | 1061 | 1083 |
| 2013 | 1101 | 1195 | 1292 |
| 2014 | 1310 | 1364 | 1400 |
| 2015 | 1413 | 1443 | 1467 |
| 2016 | 1410 | 1465 | 1556 |
| 2017 | 1589 | 1623 | 1703 |
| 2018 | 1705 | 1743 | 1793 |
| 2019 | 1691 | 1778 | 1813 |
| 2020 | 1645 | 1833 | 1928 |
| 2021 | 1988 | 2000 | 2000 |
| 2022 | 2000 | 2000 | 2000 |
| 2023 | 2000 | 2000 | 2000 |
| 2024 | 2000 | 2000 | 2000 |
| 2025 | 2000 | 2000 | 2000 |
| 2026 | 2000 | 2000 | 2000 |
| 2027 | 2000 | 2000 | 2000 |

Nota: median nilai dagangan 60 hari memerlukan >= 50 bar sah; ticker ditanda dan ticker yang tidak pernah layak dibuang daripada harga_*.parquet (senarai penuh dalam qc.csv). Tiada saham delist (bias survivorship).
