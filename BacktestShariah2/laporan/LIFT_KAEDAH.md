# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-16 04:47 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **57,393 saham-hari** dengan ufuk 10 sesi lengkap, 32 hari beli, 229 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 31.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **192** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | 57 | 18 | 8 | +0.79 | **+3.22** | +2.00 | 0.0854 | tidak | BELUM CUKUP |
| `N53X36` Supertrend + ADX>25 → keluar s | 153 | 18 | 5 | -1.08 | **+2.92** | +0.90 | 0.4182 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 84 | 24 | 8 | +1.15 | **+2.70** | +2.76 | 0.0282 | tidak | BELUM CUKUP |
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | 30 | 16 | 6 | -1.30 | **+2.54** | +1.69 | 0.1518 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 58 | 19 | 6 | -1.21 | **+2.44** | +1.40 | 0.2193 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 70 | 7 | 7 | -1.97 | **+2.07** | +1.96 | 0.0975 | tidak | BELUM CUKUP |
| `N25X36` Supertrend + EMA + ADX>23 → ke | 152 | 18 | 5 | -2.50 | **+1.89** | +0.76 | 0.4884 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 167 | 23 | 7 | -0.52 | **+1.82** | +2.42 | 0.0516 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 278 | 28 | 8 | +0.62 | **+1.72** | +2.30 | 0.0551 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 346 | 31 | 8 | +0.34 | **+1.60** | +1.48 | 0.1819 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 316 | 28 | 7 | +0.07 | **+1.54** | +2.12 | 0.0781 | tidak | BELUM CUKUP |
| `N119X13` 3 tutup turun berturut → kelua | 296 | 16 | 5 | -1.86 | **+1.50** | +3.29 | 0.0301 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 555 | 32 | 8 | -0.24 | **+1.46** | +2.22 | 0.0620 | tidak | BELUM CUKUP |
| `N24X36` Supertrend(10,3) + ADX>20 → ke | 204 | 19 | 5 | -2.45 | **+1.46** | +0.57 | 0.5988 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 418 | 29 | 8 | +0.19 | **+1.44** | +2.65 | 0.0328 | tidak | BELUM CUKUP |
| `N40X16` OBV tinggi baharu + MA50 → kel | 130 | 19 | 5 | -1.74 | **+1.27** | +0.92 | 0.4091 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 216 | 28 | 8 | -0.89 | **+1.24** | +2.10 | 0.0739 | tidak | BELUM CUKUP |
| `M134` First Kiss After Daylight (Lan | 73 | 24 | 8 | -0.17 | **+1.24** | +0.76 | 0.4731 | tidak | BELUM CUKUP |
| `N40X36` OBV tinggi baharu + MA50 → kel | 107 | 19 | 5 | -1.70 | **+1.20** | +0.80 | 0.4710 | tidak | BELUM CUKUP |
| `N16X13` RSI2<10 tanpa penapis → keluar | 317 | 17 | 5 | -0.44 | **+1.03** | +1.39 | 0.2356 | tidak | BELUM CUKUP |
| `N16X15` RSI2<10 tanpa penapis → ekori  | 289 | 17 | 5 | -0.63 | **+1.01** | +1.28 | 0.2691 | tidak | BELUM CUKUP |
| `M127` Slingshot Bullish | 115 | 21 | 7 | -1.01 | **+0.99** | +0.92 | 0.3943 | tidak | BELUM CUKUP |
| `N42X15` Lonjakan volum 2x → ekori Chan | 220 | 18 | 5 | -3.25 | **+0.96** | +1.14 | 0.3179 | tidak | BELUM CUKUP |
| `N64X14` Episodic pivot → keluar bila r | 61 | 12 | 5 | -3.20 | **+0.94** | +0.62 | 0.5710 | tidak | BELUM CUKUP |
| `N64X16` Episodic pivot → keluar bila s | 61 | 12 | 5 | -3.20 | **+0.94** | +0.62 | 0.5710 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **122** (dikira semula setiap larian). Ada 32. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
