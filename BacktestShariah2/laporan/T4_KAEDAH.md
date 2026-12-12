# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-12 22:17 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-11):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 129 · GAGAL 100 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-11. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 40 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M10` | 2026-10-16 | 40 | +9.84 | -6.59 | 1.00 | +9.84 | -9.40 | 1.49 | 2.06 | -5.91 |
| `M13` | 2026-10-16 | 40 | +9.37 | -6.63 | 1.00 | +9.37 | -9.40 | 1.41 | 2.06 | -6.06 |
| `M151` | 2026-10-16 | 40 | +8.10 | -5.48 | 1.00 | +8.10 | -9.40 | 1.48 | 2.06 | -6.40 |
| `M48` | 2026-10-16 | 40 | +7.35 | -5.73 | 1.00 | +7.35 | -9.40 | 1.28 | 2.06 | -6.53 |
| `N45X16` | 2026-11-04 | 27 | +6.93 | -8.36 | 1.00 | +6.93 | -9.08 | 0.83 | 0.96 | -5.26 |
| `M146` | 2026-10-16 | 40 | +6.11 | -7.02 | 1.00 | +6.11 | -9.40 | 0.87 | 2.06 | -6.93 |
| `M33` | 2026-10-16 | 40 | +5.54 | -7.28 | 1.00 | +5.54 | -9.40 | 0.76 | 2.06 | -7.09 |
| `N202X36` | 2026-11-13 | 20 | +4.70 | -2.83 | 1.00 | +4.70 | -9.31 | 1.66 | 0.83 | -5.21 |
| `M39` | 2026-10-16 | 40 | +4.42 | -6.53 | 1.00 | +4.42 | -9.40 | 0.68 | 2.06 | -7.41 |
| `M132` | 2026-10-16 | 40 | +4.14 | -7.69 | 1.00 | +4.14 | -9.40 | 0.54 | 2.06 | -7.49 |
| `N36X36` | 2026-11-04 | 27 | +3.70 | -9.38 | 1.00 | +3.70 | -9.08 | 0.39 | 0.96 | -6.18 |
| `N201X36` | 2026-11-13 | 20 | +3.06 | -7.48 | 1.00 | +3.06 | -9.31 | 0.41 | 0.83 | -5.66 |
| `M104` | 2026-11-06 | 25 | +2.80 | -1.18 | 1.00 | +2.80 | -6.34 | 2.37 | 0.99 | -3.64 |
| `M158` | 2026-10-16 | 40 | +2.53 | -10.78 | 0.93 | +2.35 | -9.40 | 0.23 | 2.06 | -7.93 |
| `N42X14` | 2026-11-04 | 27 | +2.31 | -12.30 | 0.81 | +1.88 | -9.08 | 0.19 | 0.96 | -6.54 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

