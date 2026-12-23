# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-23 10:29 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-21):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 129 · GAGAL 100 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-22. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 47 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M13` | 2026-10-16 | 47 | +12.26 | -6.63 | 1.00 | +12.26 | -6.06 | 1.85 | 1.39 | -2.98 |
| `M48` | 2026-10-16 | 47 | +11.12 | -5.73 | 1.00 | +11.12 | -6.06 | 1.94 | 1.39 | -3.21 |
| `M10` | 2026-10-16 | 47 | +10.16 | -6.70 | 1.00 | +10.16 | -6.06 | 1.52 | 1.39 | -3.51 |
| `N45X16` | 2026-11-04 | 34 | +7.86 | -8.36 | 1.00 | +7.86 | -5.30 | 0.94 | 0.44 | -2.69 |
| `N42X14` | 2026-11-04 | 34 | +7.70 | -12.30 | 0.81 | +6.26 | -5.30 | 0.63 | 0.44 | -2.69 |
| `M158` | 2026-10-16 | 47 | +7.02 | -10.78 | 0.93 | +6.51 | -6.06 | 0.65 | 1.39 | -4.41 |
| `M146` | 2026-10-16 | 47 | +6.92 | -7.02 | 1.00 | +6.92 | -6.06 | 0.99 | 1.39 | -4.42 |
| `N124X15` | 2026-11-04 | 34 | +6.07 | -13.66 | 0.73 | +4.44 | -5.30 | 0.44 | 0.44 | -3.19 |
| `M33` | 2026-10-16 | 47 | +5.56 | -7.28 | 1.00 | +5.56 | -6.06 | 0.76 | 1.39 | -4.78 |
| `M151` | 2026-10-16 | 47 | +5.47 | -5.48 | 1.00 | +5.47 | -6.06 | 1.00 | 1.39 | -4.82 |
| `M104` | 2026-11-06 | 32 | +5.28 | -1.18 | 1.00 | +5.28 | -2.64 | 4.46 | 0.91 | -0.55 |
| `M25` | 2026-10-16 | 47 | +5.27 | -7.99 | 1.00 | +5.27 | -6.06 | 0.66 | 1.39 | -4.89 |
| `N204X36` | 2026-11-20 | 22 | +4.72 | -7.03 | 1.00 | +4.72 | +0.69 | 0.67 | 0.95 | +1.90 |
| `N25X36` | 2026-11-04 | 34 | +4.71 | -4.46 | 1.00 | +4.71 | -5.30 | 1.06 | 0.44 | -3.58 |
| `M137` | 2026-10-16 | 47 | +4.68 | -6.51 | 1.00 | +4.68 | -6.06 | 0.72 | 1.39 | -5.03 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

