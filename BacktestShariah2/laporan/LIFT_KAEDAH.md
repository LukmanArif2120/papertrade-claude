# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-31 11:27 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **77,279 saham-hari** dengan ufuk 10 sesi lengkap, 43 hari beli, 229 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 42.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **205** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | 34 | 19 | 9 | -0.14 | **+3.32** | +1.96 | 0.0850 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 94 | 29 | 9 | +1.04 | **+2.85** | +3.07 | 0.0153 | tidak | BELUM CUKUP |
| `N203X36`  | 30 | 14 | 6 | +1.41 | **+2.82** | +2.44 | 0.0587 | tidak | BELUM CUKUP |
| `N53X36` Supertrend + ADX>25 → keluar s | 205 | 29 | 7 | -0.38 | **+2.80** | +1.14 | 0.2981 | tidak | BELUM CUKUP |
| `N201X36`  | 65 | 21 | 6 | +1.45 | **+2.75** | +3.15 | 0.0255 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 68 | 23 | 8 | -0.46 | **+2.40** | +1.53 | 0.1700 | tidak | BELUM CUKUP |
| `M133` Bull Hook (Crabel) | 71 | 24 | 10 | -0.08 | **+2.21** | +1.44 | 0.1835 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 84 | 9 | 9 | -1.40 | **+2.08** | +2.27 | 0.0525 | tidak | BELUM CUKUP |
| `N119X13` 3 tutup turun berturut → kelua | 349 | 26 | 7 | -0.95 | **+1.95** | +3.43 | 0.0140 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 334 | 38 | 10 | +0.74 | **+1.81** | +2.78 | 0.0215 | tidak | BELUM CUKUP |
| `N25X36` Supertrend + EMA + ADX>23 → ke | 219 | 29 | 7 | -1.56 | **+1.77** | +1.00 | 0.3558 | tidak | BELUM CUKUP |
| `N124X36` Episodic pivot gap 8-10% → kel | 72 | 20 | 6 | -0.88 | **+1.57** | +1.01 | 0.3608 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 484 | 42 | 10 | +0.40 | **+1.53** | +1.99 | 0.0772 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 197 | 32 | 10 | -0.75 | **+1.43** | +1.98 | 0.0785 | tidak | BELUM CUKUP |
| `N45X36` Undur EMA21 cerun positif → ke | 386 | 29 | 7 | -0.49 | **+1.38** | +1.52 | 0.1787 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 424 | 39 | 10 | -0.08 | **+1.33** | +2.24 | 0.0523 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 468 | 40 | 10 | +0.09 | **+1.32** | +2.67 | 0.0255 | tidak | BELUM CUKUP |
| `N66X36` 52w tinggi + pengesahan 1% → k | 56 | 17 | 6 | -2.74 | **+1.26** | +0.76 | 0.4836 | tidak | BELUM CUKUP |
| `N40X36` OBV tinggi baharu + MA50 → kel | 163 | 29 | 7 | -1.28 | **+1.25** | +1.20 | 0.2743 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 283 | 38 | 10 | -0.99 | **+1.24** | +2.45 | 0.0370 | tidak | BELUM CUKUP |
| `N24X36` Supertrend(10,3) + ADX>20 → ke | 317 | 30 | 7 | -1.56 | **+1.24** | +0.73 | 0.4902 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 728 | 43 | 10 | -0.65 | **+1.12** | +1.86 | 0.0956 | tidak | BELUM CUKUP |
| `M08` SMA20 + SMA200 | 389 | 41 | 10 | -0.05 | **+1.07** | +2.14 | 0.0607 | tidak | BELUM CUKUP |
| `N53X17` Supertrend + ADX>25 → keluar b | 155 | 26 | 7 | -2.52 | **+1.03** | +0.93 | 0.3903 | tidak | BELUM CUKUP |
| `N202X36`  | 174 | 20 | 6 | +1.42 | **+0.99** | +1.00 | 0.3629 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **134** (dikira semula setiap larian). Ada 43. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
