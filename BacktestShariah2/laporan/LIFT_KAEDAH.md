# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-17 09:05 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **62,345 saham-hari** dengan ufuk 10 sesi lengkap, 34 hari beli, 229 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 33.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **196** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | 31 | 17 | 7 | -0.29 | **+3.60** | +2.00 | 0.0918 | tidak | BELUM CUKUP |
| `N53X36` Supertrend + ADX>25 → keluar s | 165 | 20 | 5 | -1.36 | **+2.75** | +0.91 | 0.4132 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 90 | 26 | 8 | +0.78 | **+2.63** | +2.81 | 0.0260 | tidak | BELUM CUKUP |
| `M133` Bull Hook (Crabel) | 61 | 19 | 8 | -0.12 | **+2.61** | +1.64 | 0.1455 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 58 | 19 | 6 | -1.21 | **+2.44** | +1.40 | 0.2193 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 70 | 7 | 7 | -1.97 | **+2.07** | +1.97 | 0.0970 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 169 | 24 | 8 | -0.57 | **+1.81** | +2.46 | 0.0432 | tidak | BELUM CUKUP |
| `N25X36` Supertrend + EMA + ADX>23 → ke | 167 | 20 | 5 | -2.81 | **+1.67** | +0.74 | 0.5010 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 285 | 30 | 8 | +0.45 | **+1.67** | +2.27 | 0.0577 | tidak | BELUM CUKUP |
| `N119X13` 3 tutup turun berturut → kelua | 305 | 17 | 5 | -1.93 | **+1.54** | +3.44 | 0.0263 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 319 | 30 | 8 | -0.04 | **+1.47** | +2.03 | 0.0817 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 424 | 31 | 8 | +0.14 | **+1.47** | +2.78 | 0.0271 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 372 | 33 | 8 | -0.10 | **+1.46** | +1.43 | 0.1949 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 232 | 30 | 8 | -0.96 | **+1.45** | +2.55 | 0.0381 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 586 | 34 | 8 | -0.60 | **+1.35** | +2.11 | 0.0729 | tidak | BELUM CUKUP |
| `N24X36` Supertrend(10,3) + ADX>20 → ke | 225 | 21 | 5 | -2.77 | **+1.30** | +0.56 | 0.6047 | tidak | BELUM CUKUP |
| `M134` First Kiss After Daylight (Lan | 75 | 25 | 8 | -0.32 | **+1.17** | +0.74 | 0.4814 | tidak | BELUM CUKUP |
| `N40X36` OBV tinggi baharu + MA50 → kel | 121 | 21 | 5 | -2.13 | **+1.14** | +0.85 | 0.4451 | tidak | BELUM CUKUP |
| `N40X16` OBV tinggi baharu + MA50 → kel | 147 | 21 | 5 | -2.24 | **+1.12** | +0.90 | 0.4191 | tidak | BELUM CUKUP |
| `M127` Slingshot Bullish | 118 | 23 | 7 | -0.98 | **+1.12** | +1.03 | 0.3420 | tidak | BELUM CUKUP |
| `N66X36` 52w tinggi + pengesahan 1% → k | 47 | 13 | 5 | -3.65 | **+1.01** | +0.53 | 0.6235 | tidak | BELUM CUKUP |
| `N16X13` RSI2<10 tanpa penapis → keluar | 328 | 19 | 5 | -0.69 | **+0.92** | +1.28 | 0.2699 | tidak | BELUM CUKUP |
| `M118` Expansion Pivot (Cooper) | 113 | 25 | 7 | -2.20 | **+0.87** | +0.84 | 0.4351 | tidak | BELUM CUKUP |
| `N16X15` RSI2<10 tanpa penapis → ekori  | 297 | 19 | 5 | -0.87 | **+0.87** | +1.12 | 0.3256 | tidak | BELUM CUKUP |
| `M107` Golden Cross SMA50/200 | 56 | 25 | 7 | -1.82 | **+0.84** | +0.86 | 0.4207 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **122** (dikira semula setiap larian). Ada 34. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
