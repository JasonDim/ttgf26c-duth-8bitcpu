# Verification: 8bitcpu-v1

- upstream commit: `6c3503d101b90e18424afa98050c2098826ddf58`
- migration commit: `e7a52cf1100ee8737ff19262b7888dd6f4539e1c` (branch ttgf26c-migration)
- flow: LibreLane 3.0.14, PDK gf180mcuD 54435919abffb937387ec956209f9cf5fd2dfbee (harden/GL), precheck PDK e8daeda7, tt-support-tools 53ac72e
- RTL changes vs upstream: none (byte-identical)

| Step | Result |
|---|---|
| Harden (synth→PnR→signoff, GDS/LEF) | PASS |
| RTL cocotb | PASS — RESULT: PASS  testcases=1 failures=0  (/foss/designs/DUTh_TT |
| Gate-level cocotb (GF180 cells) | PASS — RESULT: PASS  testcases=1 failures=0  (/foss/designs/DUTh_TT |
| Official precheck | PASS — PRECHECK exit=0 testcases=13 failures=0  (/foss/designs/DUTh_TTGF26c_students/builds/8bitcpu-v1/final/precheck/precheck/reports/results.md) |
| Docs check + datasheet PDF (typst 0.13.1) | PASS |

## Physical / timing

| Metric | Value |
|---|---|
| stdcell_count (excl. fill/tap/endcap via synth) | 1799 |
| synth_cell_count | 1799 |
| stdcell_area_um2 | 43805.2 |
| die_bbox | 0.0 0.0 346.64 160.72 |
| utilization_stdcell | 0.856276 |
| setup_ws_worst_ns | 0.3396358845852079 |
| setup_tns_worst_ns | 0 |
| hold_ws_worst_ns | 0.4357387907161816 |
| hold_tns_worst_ns | 0 |
| setup_vio_count | 0 |
| hold_vio_count | 0 |
| setup_r2r_ws_worst_ns | 10.811004 |
| max_slew_vio | 377 |
| max_cap_vio | 1 |
| max_fanout_vio | 1 |
| route_drc_errors | 0 |
| route_wirelength_um | 62100 |
| magic_drc_errors | 0 |
| klayout_drc_errors | n/a |
| lvs_errors | 0 |
| lvs_unmatched | 0 |
| antenna_violating_nets | 0 |
| antenna_violating_pins | 0 |
| illegal_overlaps | 0 |
| xor_diff | n/a |
| lint_errors | 0 |
| lint_warnings | 2 |
| inferred_latches | 0 |
| power_total_W | 0.005277997814118862 |
| setup_ws[max_ff_n40C_3v60] | 17.808619083468678 |
| hold_ws[max_ff_n40C_3v60] | 0.44328719727409155 |
| setup_ws[max_ss_125C_3v00] | 0.3396358845852079 |
| hold_ws[max_ss_125C_3v00] | 2.225052205463652 |
| setup_ws[max_tt_025C_3v30] | 13.68571072982844 |
| hold_ws[max_tt_025C_3v30] | 0.97603616840263 |
| setup_ws[min_ff_n40C_3v60] | 18.016756596584578 |
| hold_ws[min_ff_n40C_3v60] | 0.4357387907161816 |
| setup_ws[min_ss_125C_3v00] | 1.2770762586682052 |
| hold_ws[min_ss_125C_3v00] | 2.2011317835877726 |
| setup_ws[min_tt_025C_3v30] | 14.032315262491702 |
| hold_ws[min_tt_025C_3v30] | 0.9634596726462911 |
| setup_ws[nom_ff_n40C_3v60] | 17.921623803359957 |
| hold_ws[nom_ff_n40C_3v60] | 0.43875804231703996 |
| setup_ws[nom_ss_125C_3v00] | 0.8551595229549164 |
| hold_ws[nom_ss_125C_3v00] | 2.210752088412835 |
| setup_ws[nom_tt_025C_3v30] | 13.874198183031151 |
| hold_ws[nom_tt_025C_3v30] | 0.9685074127928116 |

Artifacts: `/foss/designs/DUTh_TTGF26c_students/builds/8bitcpu-v1/final/harden/tt_submission/`
    5e6f8deb3c193847c43b91b0c6337a94c88c4e0d33151fb3675da91d41b464cb  tt_um_theovoltsis_cpu.gds
    858401182324a5e5dddbca748e17af82cc88e16dfe08e4a3cc3b713de42e788b  tt_um_theovoltsis_cpu.lef
    b84bce701f4c348cb6e96f666a6aade9661a1e7c3ccc150fa035ba7568927ddb  tt_um_theovoltsis_cpu.v

## Timing classification

| Item | Result |
|---|---|
| Official TT flow acceptance (setup gate = TT corners, hold = all) | PASS |
| Typical-corner (TT) setup closure @ 25.175 MHz | PASS (WNS +13.69 ns) |
| All-corner setup closure (TT/SS/FF x nom/min/max) | PASS (worst +0.34 ns) |
| All-corner hold closure | PASS (worst +0.44 ns) |
| Estimated max frequency at TT / at all corners (from WNS) | 38.4 MHz / 25.4 MHz |
| Electrical DRV warnings (max slew / cap / fanout) | 377 / 1 / 1 |

| Corner | Setup WS (ns) | Hold WS (ns) |
|---|---|---|
| max_ff_n40C_3v60 | +17.81 | +0.44 |
| max_ss_125C_3v00 | +0.34 | +2.23 |
| max_tt_025C_3v30 | +13.69 | +0.98 |
| min_ff_n40C_3v60 | +18.02 | +0.44 |
| min_ss_125C_3v00 | +1.28 | +2.20 |
| min_tt_025C_3v30 | +14.03 | +0.96 |
| nom_ff_n40C_3v60 | +17.92 | +0.44 |
| nom_ss_125C_3v00 | +0.86 | +2.21 |
| nom_tt_025C_3v30 | +13.87 | +0.97 |

## Notes (final sign-off 2026-12-07)
- **All-corner timing closes at 25.175 MHz** (unchanged VGA clock) with flow options only (DELAY 4 synthesis, post-GRT repair,
  resizer setup margins). Worst setup +0.34 ns (in→reg, max_ss), reg→reg +1.72 ns, hold +0.44 ns. The earlier build (template
  options, `final_pre_allcorner_20261207/`) had reg→reg −0.77 ns at SS (`u_controler.state` → overflow flag) and in→reg −5.96 ns.
- Artwork `thv_art`: GF180 Metal4 46/0 + PR boundary 0/0, FIXED at (72, 25) E, no PDN strap or other Metal4 inside its footprint,
  no pins (LVS clean), precheck GF180 DRC passes.
- Test change (`test/test.py`): live mode is held during the first reset (see the start-up analysis). The design is unchanged.
- Start-up: RAM has no reset. The verified procedure is in `docs/info.md` ("Start-up and initialisation"). It is verified at RTL (50 random RAM
  contents) and with four-state GL (all RAM X), with deterministic, X-free results over 3 program/reset rounds.
- Formal equivalence RTL ↔ netlist: proven (194/194).
