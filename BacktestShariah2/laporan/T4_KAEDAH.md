# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-29 07:42 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-24):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 125 · GAGAL 104 · NEGATIF 0. Rejim QQQ ON sejak 2026-12-24. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-28. **230 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 50 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-13).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M13` | 2026-10-16 | 50 | +13.06 | -6.63 | 1.00 | +13.06 | -5.29 | 1.97 | 1.40 | -1.91 |
| `M10` | 2026-10-16 | 50 | +11.01 | -6.70 | 1.00 | +11.01 | -5.29 | 1.64 | 1.40 | -2.43 |
| `M48` | 2026-10-16 | 50 | +10.17 | -5.73 | 1.00 | +10.17 | -5.29 | 1.77 | 1.40 | -2.61 |
| `N45X16` | 2026-11-04 | 37 | +8.27 | -8.36 | 1.00 | +8.27 | -4.41 | 0.99 | 0.49 | -1.72 |
| `M146` | 2026-10-16 | 50 | +7.69 | -7.02 | 1.00 | +7.69 | -5.29 | 1.09 | 1.40 | -3.36 |
| `N42X14` | 2026-11-04 | 37 | +7.45 | -12.30 | 0.81 | +6.05 | -4.41 | 0.61 | 0.49 | -1.94 |
| `M25` | 2026-10-16 | 50 | +6.74 | -7.99 | 1.00 | +6.74 | -5.29 | 0.84 | 1.40 | -3.64 |
| `M137` | 2026-10-16 | 50 | +6.66 | -6.51 | 1.00 | +6.66 | -5.29 | 1.02 | 1.40 | -3.64 |
| `M158` | 2026-10-16 | 50 | +6.26 | -10.78 | 0.93 | +5.81 | -5.29 | 0.58 | 1.40 | -3.80 |
| `M33` | 2026-10-16 | 50 | +5.98 | -7.28 | 1.00 | +5.98 | -5.29 | 0.82 | 1.40 | -3.82 |
| `N204X36` | 2026-11-20 | 25 | +5.66 | -7.03 | 1.00 | +5.66 | +1.97 | 0.81 | 1.28 | +3.07 |
| `N124X15` | 2026-11-04 | 37 | +5.62 | -13.66 | 0.73 | +4.12 | -4.41 | 0.41 | 0.49 | -2.49 |
| `M46` | 2026-10-16 | 50 | +5.53 | -4.93 | 1.00 | +5.53 | -5.29 | 1.12 | 1.40 | -3.95 |
| `M151` | 2026-10-16 | 50 | +5.50 | -5.48 | 1.00 | +5.50 | -5.29 | 1.00 | 1.40 | -3.97 |
| `M159` | 2026-10-16 | 50 | +5.18 | -10.95 | 0.91 | +4.73 | -5.29 | 0.47 | 1.40 | -3.94 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

