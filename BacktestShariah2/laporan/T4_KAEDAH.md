# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-31 14:39 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-30):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 120 · GAGAL 110 · NEGATIF 0. Rejim QQQ OFF sejak 2026-12-30. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-30. **230 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 52 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-13).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M13` | 2026-10-16 | 52 | +14.50 | -6.63 | 1.00 | +14.50 | -5.55 | 2.19 | 1.40 | -1.81 |
| `M48` | 2026-10-16 | 52 | +10.81 | -5.73 | 1.00 | +10.81 | -5.55 | 1.89 | 1.40 | -2.72 |
| `M10` | 2026-10-16 | 52 | +9.47 | -6.70 | 1.00 | +9.47 | -5.55 | 1.41 | 1.40 | -3.12 |
| `N45X16` | 2026-11-04 | 39 | +9.40 | -8.36 | 1.00 | +9.40 | -4.71 | 1.12 | 0.49 | -1.69 |
| `M146` | 2026-10-16 | 52 | +9.03 | -7.02 | 1.00 | +9.03 | -5.55 | 1.29 | 1.40 | -3.28 |
| `M159` | 2026-10-16 | 52 | +8.01 | -10.95 | 0.91 | +7.32 | -5.55 | 0.73 | 1.40 | -3.47 |
| `M158` | 2026-10-16 | 52 | +7.38 | -10.78 | 0.93 | +6.84 | -5.55 | 0.68 | 1.40 | -3.76 |
| `M25` | 2026-10-16 | 52 | +6.86 | -7.99 | 1.00 | +6.86 | -5.55 | 0.86 | 1.40 | -3.89 |
| `N42X14` | 2026-11-04 | 39 | +6.34 | -12.30 | 0.81 | +5.15 | -4.71 | 0.52 | 0.49 | -2.54 |
| `M160` | 2026-10-16 | 52 | +6.30 | -6.65 | 1.00 | +6.30 | -5.55 | 0.95 | 1.40 | -4.04 |
| `M74` | 2026-10-16 | 52 | +6.14 | -7.35 | 1.00 | +6.14 | -5.55 | 0.83 | 1.40 | -4.11 |
| `N204X36` | 2026-11-20 | 27 | +6.08 | -7.03 | 1.00 | +6.08 | +1.54 | 0.87 | 1.17 | +2.90 |
| `M137` | 2026-10-16 | 52 | +5.98 | -6.51 | 1.00 | +5.98 | -5.55 | 0.92 | 1.40 | -4.11 |
| `N28X16` | 2026-11-04 | 39 | +5.80 | -8.75 | 1.00 | +5.80 | -4.71 | 0.66 | 0.49 | -2.72 |
| `M151` | 2026-10-16 | 52 | +5.73 | -5.48 | 1.00 | +5.73 | -5.55 | 1.05 | 1.40 | -4.19 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

