# Lift MASUK setiap kaedah (gate G3)

Dijana 2027-01-01 11:26 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **79,178 saham-hari** dengan ufuk 10 sesi lengkap, 44 hari beli, 229 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 43.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **205** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | 34 | 19 | 9 | -0.14 | **+3.32** | +1.96 | 0.0850 | tidak | BELUM CUKUP |
| `N203X36`  | 31 | 15 | 6 | +1.68 | **+3.01** | +2.65 | 0.0452 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 94 | 29 | 9 | +1.04 | **+2.85** | +3.07 | 0.0153 | tidak | BELUM CUKUP |
| `N53X36` Supertrend + ADX>25 → keluar s | 208 | 30 | 7 | -0.41 | **+2.72** | +1.12 | 0.3050 | tidak | BELUM CUKUP |
| `N201X36`  | 70 | 22 | 6 | +1.50 | **+2.70** | +3.14 | 0.0256 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 69 | 24 | 8 | -0.47 | **+2.33** | +1.50 | 0.1767 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 84 | 9 | 9 | -1.40 | **+2.08** | +2.27 | 0.0525 | tidak | BELUM CUKUP |
| `N119X13` 3 tutup turun berturut → kelua | 351 | 27 | 7 | -0.95 | **+1.93** | +3.39 | 0.0147 | tidak | BELUM CUKUP |
| `M133` Bull Hook (Crabel) | 75 | 25 | 10 | -0.24 | **+1.86** | +1.24 | 0.2449 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 337 | 39 | 10 | +0.73 | **+1.79** | +2.77 | 0.0218 | tidak | BELUM CUKUP |
| `N25X36` Supertrend + EMA + ADX>23 → ke | 222 | 30 | 7 | -1.55 | **+1.72** | +0.98 | 0.3636 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 200 | 33 | 10 | -0.66 | **+1.48** | +2.09 | 0.0659 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 504 | 43 | 10 | +0.35 | **+1.46** | +1.96 | 0.0816 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 471 | 41 | 10 | +0.13 | **+1.35** | +2.79 | 0.0210 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 426 | 40 | 10 | -0.08 | **+1.33** | +2.25 | 0.0509 | tidak | BELUM CUKUP |
| `N40X36` OBV tinggi baharu + MA50 → kel | 170 | 30 | 7 | -1.13 | **+1.31** | +1.30 | 0.2408 | tidak | BELUM CUKUP |
| `N45X36` Undur EMA21 cerun positif → ke | 404 | 30 | 7 | -0.51 | **+1.30** | +1.51 | 0.1810 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 287 | 39 | 10 | -0.97 | **+1.21** | +2.40 | 0.0396 | tidak | BELUM CUKUP |
| `N124X36` Episodic pivot gap 8-10% → kel | 76 | 21 | 7 | -1.06 | **+1.19** | +0.81 | 0.4496 | tidak | BELUM CUKUP |
| `N66X36` 52w tinggi + pengesahan 1% → k | 58 | 18 | 7 | -2.73 | **+1.13** | +0.70 | 0.5112 | tidak | BELUM CUKUP |
| `N53X17` Supertrend + ADX>25 → keluar b | 157 | 27 | 7 | -2.41 | **+1.10** | +0.99 | 0.3593 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 743 | 44 | 10 | -0.64 | **+1.09** | +1.84 | 0.0992 | tidak | BELUM CUKUP |
| `N24X36` Supertrend(10,3) + ADX>20 → ke | 328 | 31 | 7 | -1.61 | **+1.08** | +0.66 | 0.5331 | tidak | BELUM CUKUP |
| `N202X36`  | 175 | 21 | 6 | +1.48 | **+1.06** | +1.11 | 0.3192 | tidak | BELUM CUKUP |
| `N40X16` OBV tinggi baharu + MA50 → kel | 212 | 31 | 7 | -1.44 | **+0.99** | +1.10 | 0.3150 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **135** (dikira semula setiap larian). Ada 44. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
