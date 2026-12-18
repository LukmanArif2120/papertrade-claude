# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-18 12:54 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-17):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 124 · GAGAL 105 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-17. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 44 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M48` | 2026-10-16 | 44 | +10.26 | -5.73 | 1.00 | +10.26 | -7.18 | 1.79 | 1.01 | -4.67 |
| `M13` | 2026-10-16 | 44 | +10.21 | -6.63 | 1.00 | +10.21 | -7.18 | 1.54 | 1.01 | -4.75 |
| `M10` | 2026-10-16 | 44 | +9.31 | -6.70 | 1.00 | +9.31 | -7.18 | 1.39 | 1.01 | -4.97 |
| `N42X14` | 2026-11-04 | 31 | +6.97 | -12.30 | 0.81 | +5.66 | -6.58 | 0.57 | 0.11 | -4.11 |
| `N45X16` | 2026-11-04 | 31 | +6.58 | -8.36 | 1.00 | +6.58 | -6.58 | 0.79 | 0.11 | -4.28 |
| `M151` | 2026-10-16 | 44 | +6.58 | -5.48 | 1.00 | +6.58 | -7.18 | 1.20 | 1.01 | -5.74 |
| `M146` | 2026-10-16 | 44 | +5.48 | -7.02 | 1.00 | +5.48 | -7.18 | 0.78 | 1.01 | -6.03 |
| `M104` | 2026-11-06 | 29 | +4.97 | -1.18 | 1.00 | +4.97 | -4.21 | 4.20 | 0.33 | -1.90 |
| `N124X15` | 2026-11-04 | 31 | +4.94 | -13.66 | 0.73 | +3.62 | -6.58 | 0.36 | 0.11 | -4.72 |
| `M33` | 2026-10-16 | 44 | +4.53 | -7.28 | 1.00 | +4.53 | -7.18 | 0.62 | 1.01 | -6.28 |
| `M46` | 2026-10-16 | 44 | +4.50 | -4.93 | 1.00 | +4.50 | -7.18 | 0.91 | 1.01 | -6.29 |
| `N36X36` | 2026-11-04 | 31 | +4.26 | -9.38 | 1.00 | +4.26 | -6.58 | 0.45 | 0.11 | -4.95 |
| `M30` | 2026-10-16 | 44 | +3.95 | -11.23 | 0.89 | +3.51 | -7.18 | 0.35 | 1.01 | -6.48 |
| `M158` | 2026-10-16 | 44 | +3.48 | -10.78 | 0.93 | +3.23 | -7.18 | 0.32 | 1.01 | -6.61 |
| `M137` | 2026-10-16 | 44 | +3.42 | -6.51 | 1.00 | +3.42 | -7.18 | 0.53 | 1.01 | -6.59 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

