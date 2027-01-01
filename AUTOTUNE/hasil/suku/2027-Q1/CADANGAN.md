# CADANGAN tala semula 2027-Q1 (kajian 13 SEMASA)

**Cadangan sahaja; perlu kelulusan pengguna.** Tiada fail papertrade, kaedah atau parameter semasa diubah. Semua angka ialah backtest latih (3 tahun terkini); tiada order, tiada wang sebenar.

- Kaedah dinilai: 134. Ringkasan: KEKAL 2, KEKAL (tiada calon lulus) 5, UBAH 127
- Rujukan CAGR/MDD: `k13` = k13 lama pada tetingkap lamanya; `asal` = PARAM asal kaedah pada tetingkap baharu (digunakan jika k13 lama tiada). Tetingkap berbeza: banding secara kasar sahaja.

## Cadangan ubah parameter (disusun ikut kenaikan CAGR latih)

| Kaedah | Label | Param berubah (lama → baru) | CAGR rujuk | CAGR baru | MDD rujuk | MDD baru | Rujuk |
|---|---|---|---|---|---|---|---|
| M91 | RENDAH | rolling_10 13→15; rolling_3 5→3; s14_ambang_50 32→30; s14_ambang_80 65→77; +1 | 41.6% | 64.6% | -19.8% | -20.3% | k13 |
| M39 | GAGAL | c_kali_0_85 0.6541→0.5025; sd_kali_2 2.937→2.288 | 31.2% | 51.9% | -28.6% | -28.9% | k13 |
| M92 | GAGAL | cci_50 98→74; rma_atr_14 17→22; rma_atr_kali_2 2.022→2.311 | 4.9% | 23.6% | -28.1% | -29.6% | k13 |
| M111 | RENDAH | close_kali_0_88 0.5272→0.7965; m 4.389→3.83; n 9→6; rolling_50 55→87; +1 | 23.9% | 34.6% | -24.2% | -28.4% | k13 |
| M03 | RENDAH | l_kali_0_99 0.7684→0.6298; rolling_20 37→32; rsi_14 27→28; sd_kali_2 1.998→1.902 | 22.0% | 32.6% | -15.2% | -15.5% | k13 |
| M132 | RENDAH | henti_atr 2.618→5.282; keluar_chan 2.799→4.029; keluar_chan_tinggi 43→15; t_tolak_5 7→3; + | 19.0% | 29.5% | -21.6% | -21.4% | k13 |
| M44 | GAGAL | iloc_kali_0_92 0.8329→0.9412; open_kali_0_92 0.762→0.7165; rolling_25 17→24; rolling_50 97 | 23.5% | 33.8% | -22.5% | -20.6% | k13 |
| M33 | RENDAH | high_ambang_0_25 0.1731→0.327; rolling_20 14→10; supertrend_10 13→11; supertrend_k_3_0 4.1 | 17.3% | 27.1% | -18.6% | -21.7% | k13 |
| M155 | GAGAL | had_henti 0.4684→0.4576; henti_atr 4.037→3.452; stoch_k_13 16→7; stoch_k_21 39→26; +2 | 34.6% | 44.0% | -30.0% | -22.5% | k13 |
| M07 | GAGAL | adr_ambang_0_04 0.0321→0.0341; adr_kali_3 1.687→2.027; rolling_10 15→19; rolling_20 24→39; | 26.3% | 35.6% | -14.8% | -26.2% | k13 |
| M87 | GAGAL | hr_kali_0_9 0.8977→0.8836; open_kali_0_92 0.7659→0.848; p3_tambah_0_1 0.1154→0.1153; p_d_a | 25.6% | 33.6% | -25.5% | -19.5% | k13 |
| M142 | RENDAH | henti_atr 4.886→5.083; keluar_chan 5.824→5.718; keluar_chan_atr 14→11; keluar_chan_tinggi  | 29.7% | 37.7% | -23.5% | -19.9% | k13 |
| M77 | GAGAL | clv_ambang_0_6 0.3842→0.585; rolling_20 11→12; rolling_200 105→204; rolling_5 7→10; +2 | 35.1% | 43.1% | -25.9% | -22.7% | k13 |
| M31 | GAGAL | rolling_20 15→24; sd_kali_2 2.42→2.424; shift_5 8→10 | 36.4% | 44.0% | -20.7% | -26.3% | k13 |
| M106 | GAGAL | a14_kali_2 2.734→1.907; adx_ambang_25 17→32; adx_kali_13 10.78→18.01; dmi_14 8→16 | 3.3% | 10.6% | -5.6% | -27.5% | k13 |
| M28 | GAGAL | ambang 1.851→3.961; atrw_14 7→27; l_kali_0_99 0.7956→0.5811; l_kali_1_01 0.8548→0.9526; +1 | 25.1% | 31.9% | -8.6% | -23.1% | k13 |
| M123 | RENDAH | cci_20 30→17; had_henti 0.797→0.445; henti_low 1→2; keluar_sma 74→70 | 21.5% | 27.4% | -29.0% | -29.4% | k13 |
| M66 | GAGAL | akhir_999 1445→575; rolling_4 3→2; rolling_50 76→78; s50_kali_1_02 1.251→1.293; +1 | 37.0% | 42.7% | -17.0% | -24.1% | k13 |
| M57 | GAGAL | c_ambang_0_15 0.1962→0.1344; rolling_10 15→13; rolling_50 71→81; rolling_63 57→55; +1 | 35.6% | 40.8% | -27.5% | -27.8% | k13 |
| M131 | RENDAH | had_henti 0.8709→0.8641; henti_atr 2.902→2.958 | 8.1% | 13.3% | -26.5% | -26.5% | k13 |
| M138 | RENDAH | had_henti 0.607→0.5346; henti_atr 3.203→3.139; rolling_20 25→28; v_kali_3 4.402→4.363; +1 | 27.8% | 32.9% | -18.2% | -27.0% | k13 |
| M125 | GAGAL | had_henti 0.9284→0.7447; henti_atr 3.592→3.081 | 20.4% | 25.3% | -28.8% | -23.0% | k13 |
| M49 | RENDAH | rolling_26 39→38; rolling_52 28→82; shift_26 46→44 | 15.6% | 20.0% | -25.7% | -28.7% | k13 |
| M32 | GAGAL | h_kali_0_8 0.8315→0.8513; r_ambang_0_02 0.02894→0.01061; r_ambang_0_04 0.0489→0.04203; rol | 39.5% | 43.8% | -23.6% | -23.1% | k13 |
| M47 | GAGAL | adx_14 15→14; ewm_span_20 29→28; rolling_20 15→22 | 7.5% | 11.5% | -9.3% | -7.0% | k13 |
| M90 | RENDAH | rma_atr_kali_2 2.243→2.869; roc_kali_3 4.448→2.362; roc_kali_4 2.896→4.33; rolling_10 15→9 | 29.4% | 33.1% | -25.4% | -21.3% | k13 |
| M139 | RENDAH | atr_kali_0_5 0.6416→0.6943; had_henti 0.5212→0.4914; henti_pct 13.53→12.02; sma_10 8→10; + | 27.8% | 31.3% | -15.7% | -14.8% | k13 |
| M130 | RENDAH | had_henti 0.8282→0.8384; henti_atr 2.444→4.68; pb_kali_1_5 2.064→1.646; rolling_20 10→15;  | 28.0% | 31.3% | -22.1% | -15.9% | k13 |
| M35 | GAGAL | rolling_10 18→14; rolling_200 309→286; rolling_50 41→55; s10_kali_1_02 0.9391→0.9554 | 11.9% | 15.1% | -19.9% | -20.6% | k13 |
| M29 | RENDAH | p1 72→99; p2 81→185; p3 455→383; r75_ambang_50 26→37; +1 | 23.7% | 26.8% | -16.9% | -24.4% | k13 |
| M76 | GAGAL | clv_ambang_0_6 0.3885→0.8718; n 60→52; rolling_200 193→206; rolling_3 2→3; +1 | 22.6% | 25.2% | -26.9% | -25.2% | k13 |
| M148 | GAGAL | had_henti 0.794→0.712; henti_pct 5.656→7.415; keluar_ema 20→15; pulang_5_0 6.98→7.07; +2 | 8.5% | 10.8% | -24.2% | -26.4% | k13 |
| M48 | RENDAH | adx_ambang_30 29→39; high_tambah_0_125 0.1044→0.1053; rendah_ambang_2 2→1; rolling_3 5→4;  | 38.4% | 40.4% | -16.6% | -20.9% | k13 |
| M136 | RENDAH | had_henti 0.687→0.7426; henti_pct 13.15→13.94 | 19.8% | 21.4% | -22.9% | -24.5% | k13 |
| M82 | RENDAH | e_kali_1_1 1.64→1.48; rolling_20 38→39; rolling_250 153→228; sma20_ambang_10 11→5; +1 | 37.1% | 38.7% | -29.3% | -25.8% | k13 |
| M160 | GAGAL | a_kali_3 2.929→2.55; atr_14 20→28; had_henti 0.8044→0.5423; henti_low 13→20; +2 | 32.4% | 33.8% | -18.7% | -21.2% | k13 |
| M59 | RENDAH | bawah 36→57; lb 123→41; r_ambang_40 51→44; rma_atr_14 13→16; +2 | 24.2% | 25.4% | -28.1% | -18.6% | k13 |
| M26 | RENDAH | atrw_14 18→24; l_kali_0_99 0.7665→0.7392; pivot_k_3 6→4 | 23.1% | 24.3% | -25.0% | -20.2% | k13 |
| M93 | RENDAH | mfi_ambang_20 25→18; pb_ambang_0_2 0.2006→0.1177; psar_mx_0_2 0.1684→0.2919; psar_step_0_0 | 32.6% | 33.7% | -29.2% | -29.2% | k13 |
| M146 | RENDAH | had_henti 0.7378→0.8286; henti_pct 6.435→6.039; keluar_sma 60→49; rolling_20 30→25; +1 | 24.7% | 25.6% | -19.7% | -15.9% | k13 |
| M23 | GAGAL | rolling_126 205→195; rolling_20 33→19; rolling_50 100→29; vs50_kali_1_5 1.936→1.967 | 46.3% | 46.9% | -23.9% | -21.8% | k13 |
| M40 | GAGAL | c_ambang_0_15 0.1169→0.1392; nb_kali_0_2 0.2648→0.1086; rma_atr_20 40→38; rma_atr_kali_3 2 | 16.6% | 16.8% | -13.0% | -17.0% | k13 |
| M25 | GAGAL | low_kali_0_99 0.6891→0.6126; max_a1_11 11→12; n 40→33; rolling_20 32→26; +2 | 10.3% | 9.9% | -19.3% | -25.9% | k13 |
| M105 | RENDAH | close_kali_0_88 0.563→0.5261; m 3.32→4.392; n 16→6 | 27.2% | 26.6% | -25.5% | -23.5% | k13 |
| M122 | RENDAH | had_henti 0.9446→0.4474; henti_low 4→5; macd_hist_a_12 9→24; macd_hist_b_26 38→42; +2 | 28.7% | 27.6% | -15.9% | -19.9% | k13 |
| M12 | GAGAL | psar_a0_0_02 0.01234→0.01; psar_amax_0_2 0.1319→0.293; psar_da_0_02 0.02416→0.01835; rolli | 25.3% | 24.1% | -29.3% | -30.0% | k13 |
| M153 | GAGAL | henti_pct 8.101→8.849; keluar_chan 2.402→2.337; keluar_chan_tinggi 38→39; tmax 19→17 | 25.8% | 24.4% | -28.8% | -28.2% | k13 |
| M02 | RENDAH | ewm_span_12 21→15; ewm_span_9 17→18; r 4.001→3.498; rolling_200 202→262; +2 | 41.4% | 39.7% | -23.9% | -22.4% | k13 |
| M121 | RENDAH | ema_20 14→16; had_henti 0.8614→0.7277; henti_pct 22.46→15.14; pos_ambang_0_75 0.5321→0.486 | 27.3% | 25.5% | -29.1% | -28.9% | k13 |
| M22 | RENDAH | ema_a1_10 13→12; ema_a1_20 40→25; rolling_10 5→6; rolling_20 27→30; +2 | 1.4% | -0.9% | -10.0% | -10.4% | k13 |
| M126 | GAGAL | had_henti 0.8264→0.6892; henti_atr 2.901→3.065; keluar_sma 84→94; pos_ambang_0_25 0.1347→0 | 32.8% | 30.2% | -15.0% | -12.6% | k13 |
| M18 | GAGAL | ema_a1_21 35→37 | 12.4% | 9.6% | -25.5% | -22.3% | k13 |
| M45 | RENDAH | hari_sejak_max_ambang_21 31→18; rma_atr_14 13→12; rma_atr_kali_3 1.508→1.72; shift_126 139 | 1.1% | -1.8% | -21.6% | -22.9% | k13 |
| M68 | GAGAL | ewm_span_10 19→15; ewm_span_20 25→38; n 11→17; pangsi_ambang_0_12 0.1359→0.1304; +2 | 28.5% | 25.1% | -27.7% | -12.8% | k13 |
| M56 | GAGAL | open_kali_0_8 0.8064→0.6677; shift_21 29→23 | 9.2% | 5.8% | -25.0% | -28.3% | k13 |
| M21 | GAGAL | atr_14 9→13; c_ambang_0_75 0.3867→0.6717; o_ambang_0_05 0.03467→0.03822; rolling_50 100→75 | 28.4% | 25.0% | -20.3% | -21.3% | k13 |
| M143 | RENDAH | henti_atr 4.56→4.692; keluar_chan 4.608→3.977; keluar_chan_tinggi 11→14; rolling_20 14→19; | 17.2% | 13.7% | -19.8% | -13.1% | k13 |
| M151 | GAGAL | henti_atr 1.578→1.743; keluar_chan 3.757→5.613; keluar_chan_atr 23→11; keluar_chan_tinggi  | 35.2% | 31.6% | -14.9% | -22.1% | k13 |
| M104 | GAGAL | close_kali_0_88 0.7286→0.6985; l_max 16→18; l_min 10→9; rolling_50 25→30; +2 | 39.4% | 35.7% | -18.0% | -21.6% | k13 |
| M115 | GAGAL | between_a1_5 9→8; ema_20 31→36; had_henti 0.7737→0.8695; tmax 37→34 | 18.1% | 14.0% | -18.7% | -8.7% | k13 |
| M147 | RENDAH | ema_3 6→3; had_henti 0.5518→0.7093; henti_pct 20.37→14.89; shift_3 6→5; +1 | 40.0% | 35.8% | -22.9% | -17.1% | k13 |
| M80 | RENDAH | n_atas_ambang_5 8→7; rma_atr_14 7→12; rma_atr_kali_3 3.871→4.257; rolling_10 14→11; +1 | 23.9% | 19.6% | -20.0% | -24.2% | k13 |
| M140 | GAGAL | float_ambang_40 33→34; had_henti 0.7158→0.6035; henti_atr 3.803→1.572; keluar_sma 48→45; + | 29.6% | 25.0% | -17.6% | -23.5% | k13 |
| M150 | GAGAL | ema_20 21→15; had_henti 0.9206→0.9544; henti_pct 13.1→16.45; keluar_sma 23→22; +2 | 19.8% | 15.2% | -22.0% | -24.1% | k13 |
| M81 | RENDAH | a20_kali_3 4.365→3.545; close_ambang_5 6→7; nilai20_ambang_50000000 74880127→34828047; rma | 53.5% | 48.8% | -28.2% | -29.0% | k13 |
| M102 | GAGAL | r_ambang_0_02 0.01134→0.01117; rolling_3 2→6; rolling_50 95→88; rolling_65 129→64; +2 | 25.6% | 20.8% | -31.6% | -28.5% | k13 |
| M73 | GAGAL | adx_ambang_40 57→50; rolling_5 4→5 | 17.3% | 12.5% | -16.8% | -19.5% | k13 |
| M107 | RENDAH | rma_atr_14 13→18; rma_atr_kali_3 3.903→4.392; rolling_200 164→171; rolling_50 93→95 | 37.2% | 31.3% | -22.6% | -17.4% | k13 |
| M20 | RENDAH | c_kali_2 1.312→1.347; ema_a1_10 20→7; ema_a1_15 22→14; l_kali_0_99 0.725→0.8888 | 26.3% | 20.3% | -16.9% | -23.6% | k13 |
| M99 | RENDAH | rolling_200 253→242 | 52.0% | 45.5% | -22.2% | -24.1% | k13 |
| M09 | GAGAL | a14_kali_0_5 0.6767→0.6698; a200_kali_2 1.391→1.734; bahagi_2 2.654→2.856; bahagi_2_bahagi | 34.1% | 27.6% | -16.4% | -17.2% | k13 |
| M124 | RENDAH | henti_atr 2.043→1.055; keluar_chan 3.064→4.412; keluar_chan_atr 35→20; keluar_chan_tinggi  | 23.5% | 16.9% | -26.8% | -25.5% | k13 |
| M101 | GAGAL | lc_kali_0_99 0.9825→0.9696; rolling_50 52→87 | 35.7% | 29.0% | -28.6% | -22.2% | k13 |
| M11 | GAGAL | l_kali_0_99 0.6741→0.9897; rolling_11 21→13; rolling_20 17→23; rolling_50 62→35; +1 | 22.2% | 15.3% | -28.9% | -26.7% | k13 |
| M37 | GAGAL | rolling_10 8→6; rolling_26 28→23; rolling_4 8→6; rolling_52 59→66; +1 | 28.5% | 21.3% | -21.3% | -23.8% | k13 |
| M88 | GAGAL | bm_kali_0_92 0.5429→0.9102; d2_tolak_40 76→26; d2_tolak_5 2→6; l1_kali_0_9 0.779→0.88; +2 | 39.4% | 32.2% | -26.5% | -26.4% | k13 |
| M135 | RENDAH | had_henti 0.5664→0.5601; henti_low 11→18; keluar_sma 25→28; rolling_106 204→172; +1 | 29.0% | 21.7% | -18.8% | -17.6% | k13 |
| M34 | GAGAL | a20_kali_1_5 1.543→1.14; bahagi_20 37→30; rolling_10 19→20; rolling_50 61→80; +2 | 36.6% | 28.7% | -20.2% | -23.7% | k13 |
| M41 | RENDAH | c_ambang_0_2 0.2868→0.1718; ema_sma_12 15→8; ema_sma_26 48→27; ema_sma_9 13→16; +2 | 45.3% | 37.2% | -27.1% | -17.5% | k13 |
| M19 | GAGAL | l_kali_0_99 0.6254→0.7602; rolling_20 30→40; shift_3 2→6; tmax 39→37 | 25.3% | 17.1% | -19.5% | -24.2% | k13 |
| M137 | RENDAH | a_kali_4 5.793→5.575; atr_kali_6 6.354→4.327; henti_atr 3.596→3.182; keluar_chan 2.807→3.2 | 36.6% | 28.1% | -23.0% | -19.1% | k13 |
| M128 | GAGAL | h_ambang_0_45 0.5525→0.5752; had_henti 0.7012→0.7141; henti_pct 8.095→12.25; keluar_sma 38 | 23.3% | 14.7% | -21.1% | -28.7% | k13 |
| M36 | RENDAH | n_kali_2 1.986→1.691; out_kali_19 24.53→21.25; rolling_50 79→81; rolling_55 66→68 | 52.7% | 43.8% | -19.4% | -25.7% | k13 |
| M118 | RENDAH | had_henti 0.6671→0.8697; henti_low 10→9; keluar_sma 96→81; rolling_9 17→12; +1 | 34.1% | 25.0% | -16.1% | -18.8% | k13 |
| M14 | GAGAL | rolling_50 56→53; shift_2 4→3 | 15.5% | 5.9% | -23.2% | -26.8% | k13 |
| M05 | RENDAH | ewm_span_12 17→18; p2_ambang_5 3→2; p_p2_ambang_5_ambang_40 24→28; p_q2_ambang_5_ambang_40 | 38.0% | 28.3% | -21.5% | -15.7% | k13 |
| M100 | GAGAL | b_kali_1_03 1.019→0.7963; np_ambang_2 3→1; np_ambang_3 3→4; np_ambang_5 4→2; +2 | 24.6% | 14.8% | -10.6% | -22.7% | k13 |
| M141 | RENDAH | a_kali_3 4.417→4.44; atr_14 20→21; had_henti 0.7573→0.6969; henti_atr 1.372→1.668; +1 | 37.4% | 27.5% | -14.4% | -15.6% | k13 |
| M120 | RENDAH | c_ambang_30 32→43; had_henti 0.9287→0.9428; keluar_sma 96→94; rolling_5 9→4; +1 | 18.9% | 8.9% | -17.7% | -18.2% | k13 |
| M134 | RENDAH | henti_atr 2.922→2.886; keluar_chan 3.233→5.193; keluar_chan_atr 44→20; keluar_chan_tinggi  | 26.2% | 15.9% | -16.2% | -18.6% | k13 |
| M55 | GAGAL | rolling_3 6→4; rolling_4 7→6; shift_10 7→10 | 27.9% | 17.5% | -24.3% | -24.6% | k13 |
| M157 | RENDAH | ema_21 23→16; had_henti 0.7947→0.7877; henti_pct 6.556→8.482; rolling_50 91→85 | 31.3% | 20.8% | -14.4% | -13.9% | k13 |
| M133 | RENDAH | atr_kali_6 3.171→6.353; had_henti 0.9096→0.4471; henti_atr 1.217→2.372; keluar_sma 96→85;  | 41.4% | 30.5% | -17.7% | -23.2% | k13 |
| M27 | GAGAL | a14_kali_0_5 0.2774→0.271; atr_14 8→16; rolling_20 34→32; rolling_50 90→97 | 29.9% | 18.8% | -18.1% | -18.8% | k13 |
| M38 | RENDAH | n_sah 3→4; rolling_52 52→66 | 29.8% | 18.5% | -22.6% | -25.8% | k13 |
| M15 | RENDAH | atrw_14 20→24; h_kali_0_382 0.5034→0.4641; rolling_20 26→24 | 33.3% | 22.0% | -27.0% | -26.7% | k13 |
| M152 | RENDAH | had_henti 0.6058→0.4848; henti_pct 14.82→8.752; tmax 59→31 | 44.5% | 33.0% | -29.1% | -19.3% | k13 |
| ... | | 30 kaedah lagi: lihat `cadangan.json` | | | | | |

## Perlu perhatian

- Gagal/tiada hasil (0): tiada
- Tiada asas perbandingan (0): tiada

## Langkah seterusnya

Pengguna menyemak jadual, kemudian memutuskan sama ada menggantikan parameter semasa. Jalankan semula `autotune_sahkan.yml` (F6) sebelum sebarang perubahan diterima pakai. Fail ini tidak menukar apa-apa secara automatik.
