# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-24 17:19 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-23):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 127 · GAGAL 102 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-23. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 48 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M13` | 2026-10-16 | 48 | +13.27 | -6.63 | 1.00 | +13.27 | -6.16 | 2.00 | 1.44 | -2.82 |
| `M10` | 2026-10-16 | 48 | +11.18 | -6.70 | 1.00 | +11.18 | -6.16 | 1.67 | 1.44 | -3.35 |
| `M48` | 2026-10-16 | 48 | +10.89 | -5.73 | 1.00 | +10.89 | -6.16 | 1.90 | 1.44 | -3.38 |
| `N45X16` | 2026-11-04 | 35 | +8.47 | -8.36 | 1.00 | +8.47 | -5.41 | 1.01 | 0.50 | -2.63 |
| `N42X14` | 2026-11-04 | 35 | +8.29 | -12.30 | 0.81 | +6.74 | -5.41 | 0.67 | 0.50 | -2.63 |
| `M146` | 2026-10-16 | 48 | +7.72 | -7.02 | 1.00 | +7.72 | -6.16 | 1.10 | 1.44 | -4.31 |
| `M158` | 2026-10-16 | 48 | +7.37 | -10.78 | 0.93 | +6.83 | -6.16 | 0.68 | 1.44 | -4.43 |
| `N204X36` | 2026-11-20 | 23 | +6.16 | -7.03 | 1.00 | +6.16 | +0.52 | 0.88 | 1.20 | +2.21 |
| `M137` | 2026-10-16 | 48 | +6.15 | -6.51 | 1.00 | +6.15 | -6.16 | 0.95 | 1.44 | -4.74 |
| `M25` | 2026-10-16 | 48 | +6.07 | -7.99 | 1.00 | +6.07 | -6.16 | 0.76 | 1.44 | -4.78 |
| `M33` | 2026-10-16 | 48 | +5.90 | -7.28 | 1.00 | +5.90 | -6.16 | 0.81 | 1.44 | -4.80 |
| `N124X15` | 2026-11-04 | 35 | +5.84 | -13.66 | 0.73 | +4.28 | -5.41 | 0.43 | 0.50 | -3.37 |
| `M151` | 2026-10-16 | 48 | +5.55 | -5.48 | 1.00 | +5.55 | -6.16 | 1.01 | 1.44 | -4.91 |
| `M46` | 2026-10-16 | 48 | +5.24 | -4.93 | 1.00 | +5.24 | -6.16 | 1.06 | 1.44 | -4.98 |
| `N25X36` | 2026-11-04 | 35 | +5.02 | -4.46 | 1.00 | +5.02 | -5.41 | 1.13 | 0.50 | -3.61 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

