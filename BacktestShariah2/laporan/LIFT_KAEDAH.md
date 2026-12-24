# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-24 08:30 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **70,278 saham-hari** dengan ufuk 10 sesi lengkap, 38 hari beli, 229 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 37.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **203** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | 31 | 17 | 7 | -0.29 | **+3.60** | +2.01 | 0.0916 | tidak | BELUM CUKUP |
| `N53X36` Supertrend + ADX>25 → keluar s | 189 | 24 | 6 | -0.78 | **+2.96** | +1.12 | 0.3152 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 94 | 29 | 9 | +1.04 | **+2.85** | +3.07 | 0.0154 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 66 | 21 | 7 | -0.45 | **+2.63** | +1.64 | 0.1525 | tidak | BELUM CUKUP |
| `N201X36`  | 57 | 17 | 5 | +0.63 | **+2.60** | +2.83 | 0.0475 | tidak | BELUM CUKUP |
| `M133` Bull Hook (Crabel) | 66 | 22 | 9 | -0.36 | **+2.31** | +1.50 | 0.1721 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 80 | 8 | 8 | -1.66 | **+2.18** | +2.27 | 0.0573 | tidak | BELUM CUKUP |
| `N119X13` 3 tutup turun berturut → kelua | 319 | 21 | 6 | -1.42 | **+1.97** | +3.39 | 0.0194 | tidak | BELUM CUKUP |
| `N25X36` Supertrend + EMA + ADX>23 → ke | 200 | 24 | 6 | -2.11 | **+1.87** | +0.97 | 0.3772 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 317 | 34 | 9 | +0.58 | **+1.78** | +2.60 | 0.0315 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 429 | 37 | 9 | -0.02 | **+1.52** | +1.75 | 0.1179 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 183 | 28 | 9 | -0.86 | **+1.47** | +1.91 | 0.0922 | tidak | BELUM CUKUP |
| `N202X36`  | 141 | 15 | 5 | +1.66 | **+1.45** | +1.61 | 0.1837 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 406 | 34 | 9 | -0.13 | **+1.45** | +2.33 | 0.0483 | tidak | BELUM CUKUP |
| `N40X36` OBV tinggi baharu + MA50 → kel | 148 | 25 | 6 | -1.61 | **+1.39** | +1.24 | 0.2693 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 271 | 34 | 9 | -1.01 | **+1.39** | +2.63 | 0.0301 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 447 | 35 | 9 | +0.05 | **+1.38** | +2.73 | 0.0258 | tidak | BELUM CUKUP |
| `N40X16` OBV tinggi baharu + MA50 → kel | 183 | 25 | 6 | -1.83 | **+1.22** | +1.20 | 0.2851 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 660 | 38 | 9 | -0.89 | **+1.19** | +1.76 | 0.1169 | tidak | BELUM CUKUP |
| `N24X36` Supertrend(10,3) + ADX>20 → ke | 275 | 25 | 6 | -2.42 | **+1.19** | +0.62 | 0.5650 | tidak | BELUM CUKUP |
| `N124X36` Episodic pivot gap 8-10% → kel | 67 | 18 | 6 | -1.62 | **+1.12** | +0.70 | 0.5136 | tidak | BELUM CUKUP |
| `N66X36` 52w tinggi + pengesahan 1% → k | 55 | 16 | 6 | -3.01 | **+1.05** | +0.62 | 0.5622 | tidak | BELUM CUKUP |
| `N45X36` Undur EMA21 cerun positif → ke | 297 | 24 | 6 | -1.88 | **+1.04** | +0.91 | 0.4030 | tidak | BELUM CUKUP |
| `N42X15` Lonjakan volum 2x → ekori Chan | 247 | 24 | 6 | -3.11 | **+1.01** | +1.26 | 0.2631 | tidak | BELUM CUKUP |
| `N42X17` Lonjakan volum 2x → keluar bil | 299 | 24 | 6 | -2.92 | **+0.99** | +1.34 | 0.2379 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **124** (dikira semula setiap larian). Ada 38. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
