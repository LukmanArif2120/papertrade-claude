# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-18 09:55 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-16):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 120 · GAGAL 109 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-17. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 44 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M13` | 2026-10-16 | 44 | +10.15 | -6.63 | 1.00 | +10.15 | -7.18 | 1.53 | 0.97 | -4.77 |
| `M48` | 2026-10-16 | 44 | +9.18 | -5.73 | 1.00 | +9.18 | -7.18 | 1.60 | 0.97 | -4.96 |
| `M10` | 2026-10-16 | 44 | +8.49 | -6.70 | 1.00 | +8.49 | -7.18 | 1.27 | 0.97 | -5.19 |
| `N42X14` | 2026-11-04 | 31 | +6.16 | -12.30 | 0.81 | +5.01 | -6.58 | 0.50 | 0.09 | -4.35 |
| `M151` | 2026-10-16 | 44 | +6.16 | -5.48 | 1.00 | +6.16 | -7.18 | 1.12 | 0.97 | -5.86 |
| `N45X16` | 2026-11-04 | 31 | +5.83 | -8.36 | 1.00 | +5.83 | -6.58 | 0.70 | 0.09 | -4.49 |
| `M146` | 2026-10-16 | 44 | +4.80 | -7.02 | 1.00 | +4.80 | -7.18 | 0.68 | 0.97 | -6.21 |
| `N124X15` | 2026-11-04 | 31 | +4.74 | -13.66 | 0.73 | +3.47 | -6.58 | 0.35 | 0.09 | -4.78 |
| `M46` | 2026-10-16 | 44 | +4.17 | -4.93 | 1.00 | +4.17 | -7.18 | 0.85 | 0.97 | -6.38 |
| `M104` | 2026-11-06 | 29 | +4.08 | -1.18 | 1.00 | +4.08 | -4.21 | 3.45 | 0.21 | -2.16 |
| `M30` | 2026-10-16 | 44 | +3.23 | -11.23 | 0.89 | +2.88 | -7.18 | 0.29 | 0.97 | -6.68 |
| `M132` | 2026-10-16 | 44 | +2.83 | -7.69 | 1.00 | +2.83 | -7.18 | 0.37 | 0.97 | -6.80 |
| `M25` | 2026-10-16 | 44 | +2.65 | -7.99 | 1.00 | +2.65 | -7.18 | 0.33 | 0.97 | -6.82 |
| `N36X36` | 2026-11-04 | 31 | +2.64 | -9.38 | 1.00 | +2.64 | -6.58 | 0.28 | 0.09 | -5.41 |
| `M33` | 2026-10-16 | 44 | +2.59 | -7.28 | 1.00 | +2.59 | -7.18 | 0.36 | 0.97 | -6.81 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

