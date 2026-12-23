# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-23 13:54 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **68,598 saham-hari** dengan ufuk 10 sesi lengkap, 37 hari beli, 229 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 36.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **203** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | 31 | 17 | 7 | -0.29 | **+3.60** | +2.01 | 0.0916 | tidak | BELUM CUKUP |
| `N53X36` Supertrend + ADX>25 → keluar s | 185 | 23 | 6 | -0.91 | **+2.95** | +1.09 | 0.3265 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 66 | 21 | 7 | -0.45 | **+2.63** | +1.64 | 0.1525 | tidak | BELUM CUKUP |
| `M133` Bull Hook (Crabel) | 64 | 21 | 9 | -0.14 | **+2.61** | +1.73 | 0.1228 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 92 | 28 | 9 | +0.77 | **+2.55** | +2.76 | 0.0245 | tidak | BELUM CUKUP |
| `N201X36`  | 54 | 16 | 5 | +0.52 | **+2.43** | +2.66 | 0.0562 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 80 | 8 | 8 | -1.66 | **+2.18** | +2.27 | 0.0573 | tidak | BELUM CUKUP |
| `N25X36` Supertrend + EMA + ADX>23 → ke | 193 | 23 | 6 | -2.28 | **+1.82** | +0.91 | 0.4041 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 312 | 33 | 9 | +0.61 | **+1.79** | +2.57 | 0.0332 | tidak | BELUM CUKUP |
| `N202X36`  | 135 | 14 | 5 | +2.01 | **+1.70** | +2.27 | 0.0855 | tidak | BELUM CUKUP |
| `N119X13` 3 tutup turun berturut → kelua | 316 | 20 | 6 | -1.81 | **+1.60** | +3.67 | 0.0144 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 412 | 36 | 9 | -0.02 | **+1.55** | +1.71 | 0.1254 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 178 | 27 | 9 | -0.88 | **+1.50** | +1.92 | 0.0915 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 394 | 33 | 9 | -0.08 | **+1.48** | +2.30 | 0.0505 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 443 | 34 | 9 | +0.09 | **+1.41** | +2.82 | 0.0226 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 257 | 33 | 9 | -0.99 | **+1.40** | +2.57 | 0.0330 | tidak | BELUM CUKUP |
| `N24X36` Supertrend(10,3) + ADX>20 → ke | 261 | 24 | 6 | -2.46 | **+1.29** | +0.63 | 0.5538 | tidak | BELUM CUKUP |
| `N40X36` OBV tinggi baharu + MA50 → kel | 142 | 24 | 6 | -1.84 | **+1.19** | +1.02 | 0.3533 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 647 | 37 | 9 | -0.89 | **+1.18** | +1.71 | 0.1248 | tidak | BELUM CUKUP |
| `M127` Slingshot Bullish | 122 | 24 | 8 | -1.02 | **+1.15** | +1.10 | 0.3060 | tidak | BELUM CUKUP |
| `N40X16` OBV tinggi baharu + MA50 → kel | 176 | 24 | 6 | -1.97 | **+1.13** | +1.08 | 0.3314 | tidak | BELUM CUKUP |
| `M134` First Kiss After Daylight (Lan | 82 | 28 | 9 | -0.59 | **+1.10** | +0.74 | 0.4807 | tidak | BELUM CUKUP |
| `N124X36` Episodic pivot gap 8-10% → kel | 66 | 17 | 6 | -1.74 | **+1.08** | +0.67 | 0.5350 | tidak | BELUM CUKUP |
| `N42X15` Lonjakan volum 2x → ekori Chan | 244 | 23 | 6 | -3.10 | **+1.04** | +1.28 | 0.2563 | tidak | BELUM CUKUP |
| `N45X36` Undur EMA21 cerun positif → ke | 275 | 23 | 6 | -2.02 | **+1.00** | +0.82 | 0.4488 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **124** (dikira semula setiap larian). Ada 37. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
