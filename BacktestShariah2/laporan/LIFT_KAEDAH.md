# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-13 02:02 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **55,074 saham-hari** dengan ufuk 10 sesi lengkap, 31 hari beli, 227 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 30.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **175** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `N53X36` Supertrend + ADX>25 → keluar s | 152 | 17 | 5 | -1.00 | **+3.01** | +0.92 | 0.4082 | tidak | BELUM CUKUP |
| `M133` Bull Hook (Crabel) | 55 | 17 | 7 | +0.62 | **+2.95** | +1.75 | 0.1309 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 83 | 23 | 8 | +1.05 | **+2.56** | +2.61 | 0.0348 | tidak | BELUM CUKUP |
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | 30 | 16 | 6 | -1.30 | **+2.54** | +1.69 | 0.1518 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 58 | 19 | 6 | -1.21 | **+2.44** | +1.40 | 0.2193 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 70 | 7 | 7 | -1.97 | **+2.07** | +1.96 | 0.0975 | tidak | BELUM CUKUP |
| `N25X36` Supertrend + EMA + ADX>23 → ke | 151 | 17 | 5 | -2.42 | **+1.97** | +0.79 | 0.4736 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 167 | 23 | 7 | -0.52 | **+1.82** | +2.42 | 0.0516 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 276 | 27 | 7 | +0.70 | **+1.77** | +2.32 | 0.0591 | tidak | BELUM CUKUP |
| `N24X36` Supertrend(10,3) + ADX>20 → ke | 200 | 18 | 5 | -2.33 | **+1.56** | +0.60 | 0.5803 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 344 | 30 | 8 | +0.32 | **+1.56** | +1.43 | 0.1947 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 316 | 28 | 7 | +0.07 | **+1.54** | +2.12 | 0.0781 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 549 | 31 | 8 | -0.23 | **+1.45** | +2.17 | 0.0666 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 409 | 28 | 8 | +0.20 | **+1.39** | +2.48 | 0.0422 | tidak | BELUM CUKUP |
| `N40X16` OBV tinggi baharu + MA50 → kel | 121 | 18 | 5 | -1.58 | **+1.35** | +0.91 | 0.4124 | tidak | BELUM CUKUP |
| `M134` First Kiss After Daylight (Lan | 72 | 23 | 8 | -0.14 | **+1.22** | +0.75 | 0.4803 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 211 | 27 | 8 | -0.90 | **+1.19** | +1.99 | 0.0871 | tidak | BELUM CUKUP |
| `N40X36` OBV tinggi baharu + MA50 → kel | 100 | 18 | 5 | -1.65 | **+1.16** | +0.72 | 0.5099 | tidak | BELUM CUKUP |
| `M127` Slingshot Bullish | 115 | 21 | 7 | -1.01 | **+0.99** | +0.92 | 0.3943 | tidak | BELUM CUKUP |
| `M118` Expansion Pivot (Cooper) | 111 | 23 | 7 | -2.14 | **+0.88** | +0.84 | 0.4354 | tidak | BELUM CUKUP |
| `M150` Trend Bar Failure (Brooks) | 123 | 25 | 8 | -0.29 | **+0.86** | +1.10 | 0.3058 | tidak | BELUM CUKUP |
| `M100` Bulkowski Segi Empat & Segi Ti | 71 | 20 | 8 | -0.07 | **+0.80** | +0.59 | 0.5749 | tidak | BELUM CUKUP |
| `N113X16` 80-20 bar (sisi beli) → keluar | 651 | 18 | 5 | -2.33 | **+0.79** | +1.47 | 0.2146 | tidak | BELUM CUKUP |
| `M31` Band Walk (BB 20/2) | 409 | 27 | 8 | -0.51 | **+0.77** | +0.70 | 0.5050 | tidak | BELUM CUKUP |
| `N66X36` 52w tinggi + pengesahan 1% → k | 45 | 11 | 5 | -3.88 | **+0.73** | +0.37 | 0.7295 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **117** (dikira semula setiap larian). Ada 31. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
