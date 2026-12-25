# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-25 09:51 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-23):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 127 · GAGAL 102 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-24. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 49 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M13` | 2026-10-16 | 49 | +13.40 | -6.63 | 1.00 | +13.40 | -5.29 | 2.02 | 1.48 | -1.82 |
| `M10` | 2026-10-16 | 49 | +11.24 | -6.70 | 1.00 | +11.24 | -5.29 | 1.68 | 1.48 | -2.37 |
| `M48` | 2026-10-16 | 49 | +11.08 | -5.73 | 1.00 | +11.08 | -5.29 | 1.93 | 1.48 | -2.36 |
| `N42X14` | 2026-11-04 | 36 | +8.62 | -12.30 | 0.81 | +7.00 | -4.41 | 0.70 | 0.53 | -1.59 |
| `N45X16` | 2026-11-04 | 36 | +8.17 | -8.36 | 1.00 | +8.17 | -4.41 | 0.98 | 0.53 | -1.75 |
| `M146` | 2026-10-16 | 49 | +7.64 | -7.02 | 1.00 | +7.64 | -5.29 | 1.09 | 1.48 | -3.38 |
| `M158` | 2026-10-16 | 49 | +7.15 | -10.78 | 0.93 | +6.63 | -5.29 | 0.66 | 1.48 | -3.55 |
| `M25` | 2026-10-16 | 49 | +6.41 | -7.99 | 1.00 | +6.41 | -5.29 | 0.80 | 1.48 | -3.74 |
| `M137` | 2026-10-16 | 49 | +6.31 | -6.51 | 1.00 | +6.31 | -5.29 | 0.97 | 1.48 | -3.74 |
| `M33` | 2026-10-16 | 49 | +6.26 | -7.28 | 1.00 | +6.26 | -5.29 | 0.86 | 1.48 | -3.75 |
| `N204X36` | 2026-11-20 | 24 | +6.05 | -7.03 | 1.00 | +6.05 | +1.97 | 0.86 | 1.29 | +3.19 |
| `N124X15` | 2026-11-04 | 36 | +6.01 | -13.66 | 0.73 | +4.40 | -4.41 | 0.44 | 0.53 | -2.37 |
| `M151` | 2026-10-16 | 49 | +5.74 | -5.48 | 1.00 | +5.74 | -5.29 | 1.05 | 1.48 | -3.91 |
| `M46` | 2026-10-16 | 49 | +5.36 | -4.93 | 1.00 | +5.36 | -5.29 | 1.09 | 1.48 | -4.00 |
| `M160` | 2026-10-16 | 49 | +5.23 | -6.65 | 1.00 | +5.23 | -5.29 | 0.79 | 1.48 | -4.05 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

