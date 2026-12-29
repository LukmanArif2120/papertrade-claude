# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-29 15:06 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **75,450 saham-hari** dengan ufuk 10 sesi lengkap, 41 hari beli, 229 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 40.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **204** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | 34 | 19 | 9 | -0.14 | **+3.32** | +1.97 | 0.0846 | tidak | BELUM CUKUP |
| `N53X36` Supertrend + ADX>25 → keluar s | 200 | 27 | 7 | -0.37 | **+2.98** | +1.18 | 0.2813 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 94 | 29 | 9 | +1.04 | **+2.85** | +3.08 | 0.0152 | tidak | BELUM CUKUP |
| `N201X36`  | 63 | 20 | 6 | +1.26 | **+2.70** | +3.01 | 0.0298 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 68 | 23 | 8 | -0.46 | **+2.40** | +1.53 | 0.1697 | tidak | BELUM CUKUP |
| `M133` Bull Hook (Crabel) | 71 | 24 | 10 | -0.08 | **+2.21** | +1.45 | 0.1817 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 84 | 9 | 9 | -1.40 | **+2.08** | +2.28 | 0.0520 | tidak | BELUM CUKUP |
| `N119X13` 3 tutup turun berturut → kelua | 340 | 24 | 7 | -0.99 | **+2.06** | +3.50 | 0.0128 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 332 | 37 | 10 | +0.71 | **+1.81** | +2.76 | 0.0223 | tidak | BELUM CUKUP |
| `N25X36` Supertrend + EMA + ADX>23 → ke | 215 | 27 | 7 | -1.67 | **+1.80** | +1.00 | 0.3569 | tidak | BELUM CUKUP |
| `N124X36` Episodic pivot gap 8-10% → kel | 72 | 20 | 6 | -0.88 | **+1.58** | +1.01 | 0.3589 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 473 | 40 | 10 | +0.33 | **+1.56** | +2.00 | 0.0765 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 196 | 31 | 10 | -0.76 | **+1.45** | +2.00 | 0.0765 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 419 | 37 | 10 | -0.09 | **+1.37** | +2.30 | 0.0468 | tidak | BELUM CUKUP |
| `N40X36` OBV tinggi baharu + MA50 → kel | 159 | 28 | 7 | -1.33 | **+1.35** | +1.27 | 0.2517 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 458 | 38 | 10 | +0.04 | **+1.34** | +2.69 | 0.0248 | tidak | BELUM CUKUP |
| `N45X36` Undur EMA21 cerun positif → ke | 368 | 27 | 7 | -0.82 | **+1.29** | +1.37 | 0.2185 | tidak | BELUM CUKUP |
| `N24X36` Supertrend(10,3) + ADX>20 → ke | 301 | 28 | 7 | -1.82 | **+1.28** | +0.72 | 0.4959 | tidak | BELUM CUKUP |
| `N66X36` 52w tinggi + pengesahan 1% → k | 56 | 17 | 6 | -2.74 | **+1.27** | +0.76 | 0.4819 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 282 | 37 | 10 | -0.99 | **+1.26** | +2.47 | 0.0353 | tidak | BELUM CUKUP |
| `N53X17` Supertrend + ADX>25 → keluar b | 150 | 24 | 6 | -2.57 | **+1.21** | +1.02 | 0.3544 | tidak | BELUM CUKUP |
| `N202X36`  | 165 | 18 | 6 | +1.48 | **+1.16** | +1.18 | 0.2894 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 718 | 41 | 10 | -0.73 | **+1.11** | +1.81 | 0.1037 | tidak | BELUM CUKUP |
| `N40X16` OBV tinggi baharu + MA50 → kel | 200 | 28 | 7 | -1.59 | **+1.06** | +1.11 | 0.3096 | tidak | BELUM CUKUP |
| `N124X15` Episodic pivot gap 8-10% → eko | 69 | 19 | 6 | -1.72 | **+0.99** | +0.73 | 0.4969 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **134** (dikira semula setiap larian). Ada 41. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
