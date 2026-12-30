# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-30 17:43 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-29):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 123 · GAGAL 107 · NEGATIF 0. Rejim QQQ ON sejak 2026-12-24. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-29. **230 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 51 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-13).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M13` | 2026-10-16 | 51 | +13.02 | -6.63 | 1.00 | +13.02 | -5.46 | 1.96 | 1.48 | -2.11 |
| `M48` | 2026-10-16 | 51 | +10.72 | -5.73 | 1.00 | +10.72 | -5.46 | 1.87 | 1.48 | -2.65 |
| `M10` | 2026-10-16 | 51 | +10.56 | -6.70 | 1.00 | +10.56 | -5.46 | 1.57 | 1.48 | -2.73 |
| `N45X16` | 2026-11-04 | 38 | +8.36 | -8.36 | 1.00 | +8.36 | -4.61 | 1.00 | 0.56 | -1.88 |
| `M146` | 2026-10-16 | 51 | +8.05 | -7.02 | 1.00 | +8.05 | -5.46 | 1.15 | 1.48 | -3.45 |
| `N42X14` | 2026-11-04 | 38 | +7.64 | -12.30 | 0.81 | +6.21 | -4.61 | 0.62 | 0.56 | -2.06 |
| `M158` | 2026-10-16 | 51 | +7.18 | -10.78 | 0.93 | +6.66 | -5.46 | 0.67 | 1.48 | -3.72 |
| `M25` | 2026-10-16 | 51 | +6.82 | -7.99 | 1.00 | +6.82 | -5.46 | 0.85 | 1.48 | -3.81 |
| `M137` | 2026-10-16 | 51 | +6.56 | -6.51 | 1.00 | +6.56 | -5.46 | 1.01 | 1.48 | -3.86 |
| `M33` | 2026-10-16 | 51 | +6.41 | -7.28 | 1.00 | +6.41 | -5.46 | 0.88 | 1.48 | -3.89 |
| `M159` | 2026-10-16 | 51 | +5.90 | -10.95 | 0.91 | +5.39 | -5.46 | 0.54 | 1.48 | -3.93 |
| `N204X36` | 2026-11-20 | 26 | +5.87 | -7.03 | 1.00 | +5.87 | +1.69 | 0.83 | 1.28 | +2.94 |
| `N28X16` | 2026-11-04 | 38 | +5.46 | -8.75 | 1.00 | +5.46 | -4.61 | 0.62 | 0.56 | -2.72 |
| `M46` | 2026-10-16 | 51 | +5.37 | -4.93 | 1.00 | +5.37 | -5.46 | 1.09 | 1.48 | -4.18 |
| `M151` | 2026-10-16 | 51 | +5.25 | -5.48 | 1.00 | +5.25 | -5.46 | 0.96 | 1.48 | -4.22 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

