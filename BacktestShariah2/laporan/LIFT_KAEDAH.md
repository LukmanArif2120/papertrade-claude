# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-18 12:53 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **64,997 saham-hari** dengan ufuk 10 sesi lengkap, 35 hari beli, 229 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 34.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **198** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | 31 | 17 | 7 | -0.29 | **+3.60** | +2.01 | 0.0917 | tidak | BELUM CUKUP |
| `N53X36` Supertrend + ADX>25 → keluar s | 176 | 21 | 5 | -1.05 | **+2.95** | +1.04 | 0.3566 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 91 | 27 | 8 | +0.85 | **+2.66** | +2.87 | 0.0238 | tidak | BELUM CUKUP |
| `M133` Bull Hook (Crabel) | 63 | 20 | 8 | -0.22 | **+2.59** | +1.67 | 0.1384 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 58 | 19 | 6 | -1.21 | **+2.44** | +1.41 | 0.2189 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 70 | 7 | 7 | -1.97 | **+2.08** | +1.97 | 0.0964 | tidak | BELUM CUKUP |
| `N25X36` Supertrend + EMA + ADX>23 → ke | 178 | 21 | 5 | -2.52 | **+1.84** | +0.86 | 0.4370 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 172 | 25 | 8 | -0.60 | **+1.79** | +2.47 | 0.0427 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 288 | 31 | 8 | +0.54 | **+1.75** | +2.43 | 0.0454 | tidak | BELUM CUKUP |
| `N119X13` 3 tutup turun berturut → kelua | 308 | 18 | 5 | -1.89 | **+1.58** | +3.54 | 0.0239 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 401 | 34 | 8 | -0.07 | **+1.49** | +1.58 | 0.1590 | tidak | BELUM CUKUP |
| `N24X36` Supertrend(10,3) + ADX>20 → ke | 241 | 22 | 5 | -2.50 | **+1.48** | +0.68 | 0.5325 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 427 | 32 | 8 | +0.11 | **+1.43** | +2.75 | 0.0285 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 245 | 31 | 8 | -1.18 | **+1.29** | +2.36 | 0.0507 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 337 | 31 | 8 | -0.30 | **+1.29** | +1.70 | 0.1325 | tidak | BELUM CUKUP |
| `M134` First Kiss After Daylight (Lan | 77 | 26 | 8 | -0.34 | **+1.23** | +0.77 | 0.4652 | tidak | BELUM CUKUP |
| `N40X36` OBV tinggi baharu + MA50 → kel | 129 | 22 | 5 | -2.04 | **+1.12** | +0.89 | 0.4256 | tidak | BELUM CUKUP |
| `M127` Slingshot Bullish | 118 | 23 | 7 | -0.98 | **+1.12** | +1.03 | 0.3413 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 630 | 35 | 8 | -1.04 | **+1.07** | +1.52 | 0.1723 | tidak | BELUM CUKUP |
| `N42X15` Lonjakan volum 2x → ekori Chan | 240 | 21 | 5 | -3.19 | **+1.04** | +1.28 | 0.2713 | tidak | BELUM CUKUP |
| `N40X16` OBV tinggi baharu + MA50 → kel | 158 | 22 | 5 | -2.25 | **+1.04** | +0.89 | 0.4220 | tidak | BELUM CUKUP |
| `N45X36` Undur EMA21 cerun positif → ke | 229 | 21 | 5 | -2.36 | **+0.99** | +0.66 | 0.5441 | tidak | BELUM CUKUP |
| `M150` Trend Bar Failure (Brooks) | 135 | 29 | 8 | -0.51 | **+0.92** | +1.32 | 0.2278 | tidak | BELUM CUKUP |
| `N16X13` RSI2<10 tanpa penapis → keluar | 334 | 20 | 5 | -0.75 | **+0.89** | +1.24 | 0.2812 | tidak | BELUM CUKUP |
| `N47X16` NR7 + EMA9>EMA21 → keluar bila | 317 | 22 | 5 | -3.09 | **+0.89** | +1.25 | 0.2796 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **122** (dikira semula setiap larian). Ada 35. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
