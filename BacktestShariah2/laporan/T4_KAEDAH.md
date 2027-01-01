# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2027-01-01 15:02 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-31):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 113 · GAGAL 117 · NEGATIF 0. Rejim QQQ OFF sejak 2026-12-30. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-31. **230 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 53 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-13).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M13` | 2026-10-16 | 53 | +13.81 | -6.63 | 1.00 | +13.81 | -6.40 | 2.08 | 1.25 | -2.93 |
| `M48` | 2026-10-16 | 53 | +10.25 | -5.73 | 1.00 | +10.25 | -6.40 | 1.79 | 1.25 | -3.81 |
| `M10` | 2026-10-16 | 53 | +8.69 | -6.70 | 1.00 | +8.69 | -6.40 | 1.30 | 1.25 | -4.27 |
| `M146` | 2026-10-16 | 53 | +8.49 | -7.02 | 1.00 | +8.49 | -6.40 | 1.21 | 1.25 | -4.36 |
| `N45X16` | 2026-11-04 | 40 | +8.03 | -8.36 | 1.00 | +8.03 | -5.68 | 0.96 | 0.35 | -3.01 |
| `M159` | 2026-10-16 | 53 | +7.28 | -10.95 | 0.91 | +6.66 | -6.40 | 0.67 | 1.25 | -4.61 |
| `M25` | 2026-10-16 | 53 | +6.03 | -7.99 | 1.00 | +6.03 | -6.40 | 0.75 | 1.25 | -5.05 |
| `M158` | 2026-10-16 | 53 | +5.97 | -10.78 | 0.93 | +5.53 | -6.40 | 0.55 | 1.25 | -5.07 |
| `N42X14` | 2026-11-04 | 40 | +5.84 | -12.30 | 0.81 | +4.74 | -5.68 | 0.47 | 0.35 | -3.61 |
| `M160` | 2026-10-16 | 53 | +5.32 | -6.65 | 1.00 | +5.32 | -6.40 | 0.80 | 1.25 | -5.24 |
| `M151` | 2026-10-16 | 53 | +5.25 | -5.48 | 1.00 | +5.25 | -6.40 | 0.96 | 1.25 | -5.25 |
| `M74` | 2026-10-16 | 53 | +5.10 | -7.35 | 1.00 | +5.10 | -6.40 | 0.69 | 1.25 | -5.32 |
| `M137` | 2026-10-16 | 53 | +5.08 | -6.51 | 1.00 | +5.08 | -6.40 | 0.78 | 1.25 | -5.29 |
| `N28X16` | 2026-11-04 | 40 | +5.00 | -8.75 | 1.00 | +5.00 | -5.68 | 0.57 | 0.35 | -3.88 |
| `M33` | 2026-10-16 | 53 | +4.90 | -7.28 | 1.00 | +4.90 | -6.40 | 0.67 | 1.25 | -5.33 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

