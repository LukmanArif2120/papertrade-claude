# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-19 07:11 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-17):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 124 · GAGAL 105 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-18. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 45 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M13` | 2026-10-16 | 45 | +11.75 | -6.63 | 1.00 | +11.75 | -6.17 | 1.77 | 1.15 | -3.24 |
| `M48` | 2026-10-16 | 45 | +11.25 | -5.73 | 1.00 | +11.25 | -6.17 | 1.96 | 1.15 | -3.30 |
| `M10` | 2026-10-16 | 45 | +10.49 | -6.70 | 1.00 | +10.49 | -6.17 | 1.57 | 1.15 | -3.55 |
| `N42X14` | 2026-11-04 | 32 | +8.66 | -12.30 | 0.81 | +7.03 | -5.43 | 0.70 | 0.25 | -2.53 |
| `N45X16` | 2026-11-04 | 32 | +7.95 | -8.36 | 1.00 | +7.95 | -5.43 | 0.95 | 0.25 | -2.79 |
| `M146` | 2026-10-16 | 45 | +7.47 | -7.02 | 1.00 | +7.47 | -6.17 | 1.06 | 1.15 | -4.39 |
| `N124X15` | 2026-11-04 | 32 | +6.34 | -13.66 | 0.73 | +4.65 | -5.43 | 0.46 | 0.25 | -3.23 |
| `N28X16` | 2026-11-04 | 32 | +5.75 | -8.75 | 1.00 | +5.75 | -5.43 | 0.66 | 0.25 | -3.42 |
| `M158` | 2026-10-16 | 45 | +5.73 | -10.78 | 0.93 | +5.31 | -6.17 | 0.53 | 1.15 | -4.90 |
| `M33` | 2026-10-16 | 45 | +5.05 | -7.28 | 1.00 | +5.05 | -6.17 | 0.69 | 1.15 | -5.04 |
| `N36X36` | 2026-11-04 | 32 | +4.95 | -9.38 | 1.00 | +4.95 | -5.43 | 0.53 | 0.25 | -3.65 |
| `M104` | 2026-11-06 | 30 | +4.93 | -1.18 | 1.00 | +4.93 | -2.80 | 4.17 | 0.81 | -0.78 |
| `M30` | 2026-10-16 | 45 | +4.92 | -11.23 | 0.89 | +4.38 | -6.17 | 0.44 | 1.15 | -5.13 |
| `M46` | 2026-10-16 | 45 | +4.91 | -4.93 | 1.00 | +4.91 | -6.17 | 1.00 | 1.15 | -5.09 |
| `M151` | 2026-10-16 | 45 | +4.77 | -5.48 | 1.00 | +4.77 | -6.17 | 0.87 | 1.15 | -5.14 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

