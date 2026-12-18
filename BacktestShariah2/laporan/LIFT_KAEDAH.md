# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-18 09:53 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **62,345 saham-hari** dengan ufuk 10 sesi lengkap, 34 hari beli, 229 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 33.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **196** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | 31 | 17 | 7 | -0.29 | **+3.60** | +2.01 | 0.0917 | tidak | BELUM CUKUP |
| `N53X36` Supertrend + ADX>25 → keluar s | 165 | 20 | 5 | -1.38 | **+2.74** | +0.91 | 0.4145 | tidak | BELUM CUKUP |
| `M133` Bull Hook (Crabel) | 61 | 19 | 8 | -0.12 | **+2.62** | +1.64 | 0.1450 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 90 | 26 | 8 | +0.76 | **+2.61** | +2.79 | 0.0270 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 58 | 19 | 6 | -1.21 | **+2.44** | +1.41 | 0.2189 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 70 | 7 | 7 | -1.97 | **+2.08** | +1.97 | 0.0964 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 169 | 24 | 8 | -0.58 | **+1.81** | +2.46 | 0.0434 | tidak | BELUM CUKUP |
| `N25X36` Supertrend + EMA + ADX>23 → ke | 167 | 20 | 5 | -2.81 | **+1.68** | +0.74 | 0.5003 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 285 | 30 | 8 | +0.44 | **+1.66** | +2.27 | 0.0573 | tidak | BELUM CUKUP |
| `N119X13` 3 tutup turun berturut → kelua | 305 | 17 | 5 | -1.94 | **+1.54** | +3.44 | 0.0264 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 319 | 30 | 8 | -0.05 | **+1.47** | +2.03 | 0.0819 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 424 | 31 | 8 | +0.13 | **+1.47** | +2.80 | 0.0266 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 372 | 33 | 8 | -0.10 | **+1.46** | +1.44 | 0.1940 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 232 | 30 | 8 | -0.96 | **+1.45** | +2.56 | 0.0377 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 586 | 34 | 8 | -0.61 | **+1.35** | +2.11 | 0.0731 | tidak | BELUM CUKUP |
| `N24X36` Supertrend(10,3) + ADX>20 → ke | 225 | 21 | 5 | -2.77 | **+1.31** | +0.56 | 0.6040 | tidak | BELUM CUKUP |
| `M134` First Kiss After Daylight (Lan | 75 | 25 | 8 | -0.32 | **+1.18** | +0.75 | 0.4801 | tidak | BELUM CUKUP |
| `N40X36` OBV tinggi baharu + MA50 → kel | 121 | 21 | 5 | -2.15 | **+1.13** | +0.84 | 0.4495 | tidak | BELUM CUKUP |
| `M127` Slingshot Bullish | 118 | 23 | 7 | -0.98 | **+1.12** | +1.04 | 0.3398 | tidak | BELUM CUKUP |
| `N40X16` OBV tinggi baharu + MA50 → kel | 147 | 21 | 5 | -2.25 | **+1.11** | +0.89 | 0.4225 | tidak | BELUM CUKUP |
| `N66X36` 52w tinggi + pengesahan 1% → k | 47 | 13 | 5 | -3.65 | **+1.02** | +0.53 | 0.6225 | tidak | BELUM CUKUP |
| `N16X13` RSI2<10 tanpa penapis → keluar | 328 | 19 | 5 | -0.69 | **+0.92** | +1.28 | 0.2711 | tidak | BELUM CUKUP |
| `N16X15` RSI2<10 tanpa penapis → ekori  | 297 | 19 | 5 | -0.87 | **+0.88** | +1.13 | 0.3230 | tidak | BELUM CUKUP |
| `M118` Expansion Pivot (Cooper) | 113 | 25 | 7 | -2.20 | **+0.87** | +0.84 | 0.4335 | tidak | BELUM CUKUP |
| `N47X16` NR7 + EMA9>EMA21 → keluar bila | 304 | 21 | 5 | -3.23 | **+0.81** | +1.14 | 0.3190 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **122** (dikira semula setiap larian). Ada 34. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
