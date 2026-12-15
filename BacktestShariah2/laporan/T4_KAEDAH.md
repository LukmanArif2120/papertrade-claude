# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-15 09:17 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-11):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 129 · GAGAL 100 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-14. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 41 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M13` | 2026-10-16 | 41 | +8.56 | -6.63 | 1.00 | +8.56 | -9.58 | 1.29 | 1.30 | -7.10 |
| `M48` | 2026-10-16 | 41 | +7.70 | -5.73 | 1.00 | +7.70 | -9.58 | 1.34 | 1.30 | -7.27 |
| `M10` | 2026-10-16 | 41 | +7.39 | -6.59 | 1.00 | +7.39 | -9.58 | 1.12 | 1.30 | -7.39 |
| `M151` | 2026-10-16 | 41 | +6.04 | -5.48 | 1.00 | +6.04 | -9.58 | 1.10 | 1.30 | -7.78 |
| `N45X16` | 2026-11-04 | 28 | +5.91 | -8.36 | 1.00 | +5.91 | -9.31 | 0.71 | 0.24 | -6.37 |
| `M146` | 2026-10-16 | 41 | +5.25 | -7.02 | 1.00 | +5.25 | -9.58 | 0.75 | 1.30 | -7.98 |
| `M33` | 2026-10-16 | 41 | +4.55 | -7.28 | 1.00 | +4.55 | -9.58 | 0.62 | 1.30 | -8.18 |
| `M104` | 2026-11-06 | 26 | +3.50 | -1.18 | 1.00 | +3.50 | -7.34 | 2.96 | 0.09 | -4.29 |
| `M46` | 2026-10-16 | 41 | +3.05 | -4.93 | 1.00 | +3.05 | -9.58 | 0.62 | 1.30 | -8.57 |
| `N42X14` | 2026-11-04 | 28 | +2.96 | -12.30 | 0.81 | +2.40 | -9.31 | 0.24 | 0.24 | -7.16 |
| `M132` | 2026-10-16 | 41 | +2.63 | -7.69 | 1.00 | +2.63 | -9.58 | 0.34 | 1.30 | -8.72 |
| `M39` | 2026-10-16 | 41 | +2.59 | -6.53 | 1.00 | +2.59 | -9.58 | 0.40 | 1.30 | -8.73 |
| `N202X36` | 2026-11-13 | 21 | +2.52 | -2.83 | 1.00 | +2.52 | -10.00 | 0.89 | -0.07 | -6.65 |
| `M137` | 2026-10-16 | 41 | +1.53 | -6.01 | 1.00 | +1.53 | -9.58 | 0.25 | 1.30 | -9.00 |
| `N36X36` | 2026-11-04 | 28 | +1.43 | -9.38 | 1.00 | +1.43 | -9.31 | 0.15 | 0.24 | -7.65 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

