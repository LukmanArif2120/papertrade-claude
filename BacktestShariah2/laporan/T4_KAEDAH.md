# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-16 04:48 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-14):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 118 · GAGAL 111 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-15. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 42 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M13` | 2026-10-16 | 42 | +8.22 | -6.63 | 1.00 | +8.22 | -9.58 | 1.24 | 0.89 | -7.19 |
| `M48` | 2026-10-16 | 42 | +7.81 | -5.73 | 1.00 | +7.81 | -9.58 | 1.36 | 0.89 | -7.24 |
| `M10` | 2026-10-16 | 42 | +5.48 | -6.70 | 1.00 | +5.48 | -9.58 | 0.82 | 0.89 | -7.90 |
| `N45X16` | 2026-11-04 | 29 | +5.06 | -8.36 | 1.00 | +5.06 | -9.31 | 0.61 | -0.01 | -6.61 |
| `M151` | 2026-10-16 | 42 | +4.63 | -5.48 | 1.00 | +4.63 | -9.58 | 0.84 | 0.89 | -8.16 |
| `M104` | 2026-11-06 | 27 | +4.46 | -1.18 | 1.00 | +4.46 | -7.34 | 3.77 | -0.05 | -4.01 |
| `M146` | 2026-10-16 | 42 | +4.32 | -7.02 | 1.00 | +4.32 | -9.58 | 0.62 | 0.89 | -8.23 |
| `M46` | 2026-10-16 | 42 | +2.95 | -4.93 | 1.00 | +2.95 | -9.58 | 0.60 | 0.89 | -8.60 |
| `M33` | 2026-10-16 | 42 | +2.88 | -7.28 | 1.00 | +2.88 | -9.58 | 0.40 | 0.89 | -8.63 |
| `N42X14` | 2026-11-04 | 29 | +2.63 | -12.30 | 0.81 | +2.14 | -9.31 | 0.21 | -0.01 | -7.26 |
| `M39` | 2026-10-16 | 42 | +1.92 | -6.53 | 1.00 | +1.92 | -9.58 | 0.29 | 0.89 | -8.91 |
| `M25` | 2026-10-16 | 42 | +1.80 | -7.99 | 1.00 | +1.80 | -9.58 | 0.23 | 0.89 | -8.94 |
| `N202X36` | 2026-11-13 | 22 | +1.53 | -3.02 | 1.00 | +1.53 | -10.00 | 0.51 | -0.27 | -6.93 |
| `M132` | 2026-10-16 | 42 | +1.40 | -7.69 | 1.00 | +1.40 | -9.58 | 0.18 | 0.89 | -9.06 |
| `M70` | 2026-10-16 | 42 | +1.28 | -7.53 | 1.00 | +1.28 | -9.58 | 0.17 | 0.89 | -9.08 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

