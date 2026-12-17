# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-17 09:06 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-15):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 118 · GAGAL 111 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-16. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 43 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M48` | 2026-10-16 | 43 | +8.74 | -5.73 | 1.00 | +8.74 | -9.28 | 1.52 | 0.98 | -7.40 |
| `M13` | 2026-10-16 | 43 | +8.50 | -6.63 | 1.00 | +8.50 | -9.28 | 1.28 | 0.98 | -7.52 |
| `M10` | 2026-10-16 | 43 | +7.92 | -6.70 | 1.00 | +7.92 | -9.28 | 1.18 | 0.98 | -7.66 |
| `M151` | 2026-10-16 | 43 | +6.25 | -5.48 | 1.00 | +6.25 | -9.28 | 1.14 | 0.98 | -8.13 |
| `N45X16` | 2026-11-04 | 30 | +5.24 | -8.36 | 1.00 | +5.24 | -8.99 | 0.63 | 0.06 | -6.97 |
| `M146` | 2026-10-16 | 43 | +5.01 | -7.02 | 1.00 | +5.01 | -9.28 | 0.71 | 0.98 | -8.45 |
| `M104` | 2026-11-06 | 28 | +4.08 | -1.18 | 1.00 | +4.08 | -7.15 | 3.45 | -0.03 | -4.54 |
| `N42X14` | 2026-11-04 | 30 | +3.93 | -12.30 | 0.81 | +3.19 | -8.99 | 0.32 | 0.06 | -7.27 |
| `M46` | 2026-10-16 | 43 | +3.66 | -4.93 | 1.00 | +3.66 | -9.28 | 0.74 | 0.98 | -8.80 |
| `M132` | 2026-10-16 | 43 | +2.71 | -7.69 | 1.00 | +2.71 | -9.28 | 0.35 | 0.98 | -9.09 |
| `M33` | 2026-10-16 | 43 | +2.65 | -7.28 | 1.00 | +2.65 | -9.28 | 0.36 | 0.98 | -9.09 |
| `M39` | 2026-10-16 | 43 | +2.43 | -6.53 | 1.00 | +2.43 | -9.28 | 0.37 | 0.98 | -9.18 |
| `M137` | 2026-10-16 | 43 | +2.26 | -6.51 | 1.00 | +2.26 | -9.28 | 0.35 | 0.98 | -9.20 |
| `M70` | 2026-10-16 | 43 | +2.07 | -7.53 | 1.00 | +2.07 | -9.28 | 0.28 | 0.98 | -9.26 |
| `M30` | 2026-10-16 | 43 | +2.05 | -11.23 | 0.89 | +1.83 | -9.28 | 0.18 | 0.98 | -9.27 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

