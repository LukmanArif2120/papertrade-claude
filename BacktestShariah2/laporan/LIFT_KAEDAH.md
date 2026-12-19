# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-19 10:50 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **67,179 saham-hari** dengan ufuk 10 sesi lengkap, 36 hari beli, 229 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 35.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **203** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | 31 | 17 | 7 | -0.29 | **+3.60** | +2.01 | 0.0916 | tidak | BELUM CUKUP |
| `N53X36` Supertrend + ADX>25 → keluar s | 181 | 22 | 6 | -1.04 | **+2.86** | +1.03 | 0.3494 | tidak | BELUM CUKUP |
| `M133` Bull Hook (Crabel) | 64 | 21 | 9 | -0.14 | **+2.61** | +1.73 | 0.1225 | tidak | BELUM CUKUP |
| `N201X36`  | 50 | 15 | 5 | +0.47 | **+2.58** | +2.50 | 0.0671 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 92 | 28 | 9 | +0.77 | **+2.55** | +2.77 | 0.0245 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 61 | 20 | 7 | -1.24 | **+2.32** | +1.40 | 0.2100 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 80 | 8 | 8 | -1.66 | **+2.18** | +2.27 | 0.0572 | tidak | BELUM CUKUP |
| `N25X36` Supertrend + EMA + ADX>23 → ke | 187 | 22 | 6 | -2.46 | **+1.79** | +0.87 | 0.4221 | tidak | BELUM CUKUP |
| `N202X36`  | 130 | 13 | 5 | +2.10 | **+1.79** | +2.45 | 0.0701 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 302 | 32 | 9 | +0.36 | **+1.61** | +2.28 | 0.0523 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 177 | 26 | 9 | -0.81 | **+1.60** | +2.16 | 0.0626 | tidak | BELUM CUKUP |
| `N119X13` 3 tutup turun berturut → kelua | 312 | 19 | 6 | -1.90 | **+1.54** | +3.51 | 0.0171 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 409 | 35 | 9 | -0.09 | **+1.49** | +1.62 | 0.1433 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 370 | 32 | 9 | -0.17 | **+1.47** | +2.15 | 0.0637 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 434 | 33 | 9 | +0.02 | **+1.38** | +2.68 | 0.0281 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 252 | 32 | 9 | -1.13 | **+1.32** | +2.44 | 0.0404 | tidak | BELUM CUKUP |
| `N24X36` Supertrend(10,3) + ADX>20 → ke | 252 | 23 | 6 | -2.59 | **+1.30** | +0.62 | 0.5617 | tidak | BELUM CUKUP |
| `M127` Slingshot Bullish | 122 | 24 | 8 | -1.02 | **+1.15** | +1.11 | 0.3056 | tidak | BELUM CUKUP |
| `M134` First Kiss After Daylight (Lan | 81 | 27 | 9 | -0.61 | **+1.09** | +0.72 | 0.4894 | tidak | BELUM CUKUP |
| `N42X15` Lonjakan volum 2x → ekori Chan | 243 | 22 | 6 | -3.08 | **+1.08** | +1.32 | 0.2434 | tidak | BELUM CUKUP |
| `N40X36` OBV tinggi baharu + MA50 → kel | 136 | 23 | 6 | -2.09 | **+1.05** | +0.87 | 0.4244 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 635 | 36 | 9 | -1.07 | **+1.05** | +1.50 | 0.1713 | tidak | BELUM CUKUP |
| `N40X16` OBV tinggi baharu + MA50 → kel | 168 | 23 | 6 | -2.22 | **+0.99** | +0.90 | 0.4089 | tidak | BELUM CUKUP |
| `N42X17` Lonjakan volum 2x → keluar bil | 290 | 22 | 6 | -3.11 | **+0.91** | +1.21 | 0.2790 | tidak | BELUM CUKUP |
| `N47X16` NR7 + EMA9>EMA21 → keluar bila | 335 | 23 | 6 | -2.95 | **+0.91** | +1.39 | 0.2225 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **123** (dikira semula setiap larian). Ada 36. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
