# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-16 19:57 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **60,025 saham-hari** dengan ufuk 10 sesi lengkap, 33 hari beli, 229 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 32.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **194** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `N53X36` Supertrend + ADX>25 → keluar s | 157 | 19 | 5 | -1.45 | **+2.63** | +0.83 | 0.4519 | tidak | BELUM CUKUP |
| `M133` Bull Hook (Crabel) | 61 | 19 | 8 | -0.12 | **+2.61** | +1.64 | 0.1455 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 87 | 25 | 8 | +0.81 | **+2.55** | +2.64 | 0.0334 | tidak | BELUM CUKUP |
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | 30 | 16 | 6 | -1.30 | **+2.55** | +1.69 | 0.1511 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 58 | 19 | 6 | -1.21 | **+2.44** | +1.40 | 0.2193 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 70 | 7 | 7 | -1.97 | **+2.07** | +1.97 | 0.0970 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 167 | 23 | 7 | -0.52 | **+1.83** | +2.43 | 0.0514 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 280 | 29 | 8 | +0.57 | **+1.71** | +2.31 | 0.0545 | tidak | BELUM CUKUP |
| `N25X36` Supertrend + EMA + ADX>23 → ke | 157 | 19 | 5 | -2.86 | **+1.62** | +0.67 | 0.5371 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 355 | 32 | 8 | +0.17 | **+1.58** | +1.50 | 0.1773 | tidak | BELUM CUKUP |
| `N119X13` 3 tutup turun berturut → kelua | 305 | 17 | 5 | -1.93 | **+1.54** | +3.44 | 0.0263 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 317 | 29 | 8 | +0.04 | **+1.53** | +2.14 | 0.0700 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 422 | 30 | 8 | +0.13 | **+1.44** | +2.72 | 0.0297 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 579 | 33 | 8 | -0.58 | **+1.34** | +2.06 | 0.0780 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 226 | 29 | 8 | -1.05 | **+1.29** | +2.25 | 0.0589 | tidak | BELUM CUKUP |
| `N40X16` OBV tinggi baharu + MA50 → kel | 141 | 20 | 5 | -2.06 | **+1.25** | +0.97 | 0.3862 | tidak | BELUM CUKUP |
| `N24X36` Supertrend(10,3) + ADX>20 → ke | 213 | 20 | 5 | -2.80 | **+1.24** | +0.51 | 0.6399 | tidak | BELUM CUKUP |
| `N40X36` OBV tinggi baharu + MA50 → kel | 117 | 20 | 5 | -2.02 | **+1.21** | +0.87 | 0.4350 | tidak | BELUM CUKUP |
| `M134` First Kiss After Daylight (Lan | 73 | 24 | 8 | -0.21 | **+1.19** | +0.73 | 0.4893 | tidak | BELUM CUKUP |
| `N16X13` RSI2<10 tanpa penapis → keluar | 321 | 18 | 5 | -0.51 | **+1.03** | +1.41 | 0.2308 | tidak | BELUM CUKUP |
| `M127` Slingshot Bullish | 116 | 22 | 7 | -1.02 | **+1.03** | +0.96 | 0.3762 | tidak | BELUM CUKUP |
| `N16X15` RSI2<10 tanpa penapis → ekori  | 292 | 18 | 5 | -0.68 | **+1.01** | +1.30 | 0.2645 | tidak | BELUM CUKUP |
| `N66X36` 52w tinggi + pengesahan 1% → k | 46 | 12 | 5 | -3.65 | **+1.00** | +0.51 | 0.6343 | tidak | BELUM CUKUP |
| `M118` Expansion Pivot (Cooper) | 112 | 24 | 7 | -2.11 | **+0.95** | +0.91 | 0.3983 | tidak | BELUM CUKUP |
| `N45X16` Undur EMA21 cerun positif → ke | 286 | 20 | 5 | -1.85 | **+0.95** | +1.22 | 0.2896 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **121** (dikira semula setiap larian). Ada 33. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
