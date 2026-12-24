# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-24 14:20 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **72,939 saham-hari** dengan ufuk 10 sesi lengkap, 39 hari beli, 229 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 38.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **203** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | 33 | 18 | 8 | -0.02 | **+3.55** | +2.06 | 0.0788 | tidak | BELUM CUKUP |
| `N53X36` Supertrend + ADX>25 → keluar s | 194 | 25 | 6 | -0.56 | **+3.03** | +1.17 | 0.2941 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 94 | 29 | 9 | +1.04 | **+2.85** | +3.07 | 0.0153 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 67 | 22 | 7 | -0.36 | **+2.61** | +1.65 | 0.1494 | tidak | BELUM CUKUP |
| `N201X36`  | 60 | 18 | 5 | +0.83 | **+2.52** | +2.90 | 0.0442 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 80 | 8 | 8 | -1.66 | **+2.18** | +2.27 | 0.0572 | tidak | BELUM CUKUP |
| `M133` Bull Hook (Crabel) | 70 | 23 | 9 | -0.35 | **+2.04** | +1.29 | 0.2343 | tidak | BELUM CUKUP |
| `N119X13` 3 tutup turun berturut → kelua | 321 | 22 | 6 | -1.40 | **+1.98** | +3.40 | 0.0192 | tidak | BELUM CUKUP |
| `N25X36` Supertrend + EMA + ADX>23 → ke | 206 | 25 | 6 | -1.94 | **+1.89** | +1.01 | 0.3601 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 324 | 35 | 9 | +0.50 | **+1.71** | +2.54 | 0.0347 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 460 | 38 | 9 | +0.28 | **+1.62** | +2.00 | 0.0811 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 193 | 29 | 9 | -0.77 | **+1.47** | +2.01 | 0.0789 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 413 | 35 | 9 | -0.11 | **+1.41** | +2.32 | 0.0489 | tidak | BELUM CUKUP |
| `N202X36`  | 143 | 16 | 5 | +1.60 | **+1.41** | +1.52 | 0.2042 | tidak | BELUM CUKUP |
| `N40X36` OBV tinggi baharu + MA50 → kel | 152 | 26 | 6 | -1.56 | **+1.40** | +1.28 | 0.2566 | tidak | BELUM CUKUP |
| `N124X36` Episodic pivot gap 8-10% → kel | 71 | 19 | 6 | -1.20 | **+1.37** | +0.90 | 0.4082 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 274 | 35 | 9 | -1.02 | **+1.37** | +2.62 | 0.0305 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 454 | 36 | 9 | +0.03 | **+1.36** | +2.71 | 0.0266 | tidak | BELUM CUKUP |
| `N66X36` 52w tinggi + pengesahan 1% → k | 56 | 17 | 6 | -2.74 | **+1.26** | +0.75 | 0.4847 | tidak | BELUM CUKUP |
| `N24X36` Supertrend(10,3) + ADX>20 → ke | 288 | 26 | 6 | -2.15 | **+1.22** | +0.66 | 0.5377 | tidak | BELUM CUKUP |
| `N40X16` OBV tinggi baharu + MA50 → kel | 188 | 26 | 6 | -1.84 | **+1.14** | +1.13 | 0.3081 | tidak | BELUM CUKUP |
| `N53X17` Supertrend + ADX>25 → keluar b | 147 | 23 | 6 | -2.85 | **+1.12** | +0.98 | 0.3732 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 684 | 39 | 9 | -0.95 | **+1.09** | +1.70 | 0.1283 | tidak | BELUM CUKUP |
| `N45X36` Undur EMA21 cerun positif → ke | 331 | 25 | 6 | -1.65 | **+1.02** | +1.01 | 0.3602 | tidak | BELUM CUKUP |
| `M08` SMA20 + SMA200 | 370 | 37 | 9 | -0.30 | **+0.98** | +1.87 | 0.0982 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **122** (dikira semula setiap larian). Ada 39. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
