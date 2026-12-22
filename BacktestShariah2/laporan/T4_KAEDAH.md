# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-22 11:51 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-21):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 129 · GAGAL 100 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-21. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 46 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M13` | 2026-10-16 | 46 | +13.13 | -6.63 | 1.00 | +13.13 | -5.29 | 1.98 | 1.26 | -1.89 |
| `M48` | 2026-10-16 | 46 | +11.80 | -5.73 | 1.00 | +11.80 | -5.29 | 2.06 | 1.26 | -2.18 |
| `M10` | 2026-10-16 | 46 | +10.56 | -6.70 | 1.00 | +10.56 | -5.29 | 1.58 | 1.26 | -2.55 |
| `N45X16` | 2026-11-04 | 33 | +8.67 | -8.36 | 1.00 | +8.67 | -4.41 | 1.04 | 0.32 | -1.61 |
| `N42X14` | 2026-11-04 | 33 | +8.07 | -12.30 | 0.81 | +6.56 | -4.41 | 0.66 | 0.32 | -1.75 |
| `M158` | 2026-10-16 | 46 | +7.70 | -10.78 | 0.93 | +7.15 | -5.29 | 0.71 | 1.26 | -3.39 |
| `N124X15` | 2026-11-04 | 33 | +7.68 | -13.66 | 0.73 | +5.63 | -4.41 | 0.56 | 0.32 | -1.88 |
| `M146` | 2026-10-16 | 46 | +7.48 | -7.02 | 1.00 | +7.48 | -5.29 | 1.07 | 1.26 | -3.42 |
| `N36X36` | 2026-11-04 | 33 | +6.60 | -9.38 | 1.00 | +6.60 | -4.41 | 0.70 | 0.32 | -2.21 |
| `N204X36` | 2026-11-20 | 21 | +6.23 | -7.03 | 1.00 | +6.23 | +1.97 | 0.89 | 0.92 | +3.24 |
| `N42X15` | 2026-11-04 | 33 | +5.56 | -13.44 | 0.74 | +4.13 | -4.41 | 0.41 | 0.32 | -2.49 |
| `M151` | 2026-10-16 | 46 | +5.27 | -5.48 | 1.00 | +5.27 | -5.29 | 0.96 | 1.26 | -4.03 |
| `N28X16` | 2026-11-04 | 33 | +5.27 | -8.75 | 1.00 | +5.27 | -4.41 | 0.60 | 0.32 | -2.60 |
| `M33` | 2026-10-16 | 46 | +5.20 | -7.28 | 1.00 | +5.20 | -5.29 | 0.71 | 1.26 | -4.03 |
| `M25` | 2026-10-16 | 46 | +5.17 | -7.99 | 1.00 | +5.17 | -5.29 | 0.65 | 1.26 | -4.07 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

