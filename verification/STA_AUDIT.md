# All-corner STA audit: tt_um_theovoltsis_cpu

Netlist `/foss/designs/DUTh_TTGF26c_students/builds/8bitcpu-v1/final/harden/runs/wokwi/final/nl/tt_um_theovoltsis_cpu.nl.v`, SDC `/foss/designs/DUTh_TTGF26c_students/builds/8bitcpu-v1/final/harden/runs/wokwi/final/sdc/tt_um_theovoltsis_cpu.sdc` (LibreLane/TT generic constraints), propagated clocks, SPEF per RC corner.

Setup (max) worst slack ns [violating endpoints / endpoints] per path group:

| Corner | reg→reg | in→reg | reg→out | in→out | Hold worst | Hold TNS | DRV slew/cap/fanout | Unconstr. | Clk insertion min/max, skew |
|---|---|---|---|---|---|---|---|---|---|
| nom_tt_025C_3v30 | +21.15 [0/170] | +16.21 [0/150] | +16.70 [0/9] | +13.87 [0/15] | +0.97 | +0.00 | 22/1/1 | 0 | 1.39/1.58, 0.18 |
| min_tt_025C_3v30 | +21.41 [0/170] | +16.43 [0/150] | +17.04 [0/9] | +14.03 [0/15] | +0.96 | +0.00 | 22/1/1 | 0 | 1.38/1.55, 0.18 |
| max_tt_025C_3v30 | +20.84 [0/170] | +15.94 [0/150] | +16.28 [0/9] | +13.69 [0/15] | +0.98 | +0.00 | 22/1/1 | 0 | 1.42/1.60, 0.19 |
| nom_ss_125C_3v00 | +2.32 [0/170] | +0.85 [0/150] | +2.08 [0/9] | +4.26 [0/15] | +2.21 | +0.00 | 320/1/1 | 0 | 2.68/3.02, 0.34 |
| min_ss_125C_3v00 | +2.81 [0/170] | +1.28 [0/150] | +2.76 [0/9] | +4.57 [0/15] | +2.20 | +0.00 | 272/1/1 | 0 | 2.65/2.98, 0.33 |
| max_ss_125C_3v00 | +1.72 [0/170] | +0.34 [0/150] | +1.28 [0/9] | +3.90 [0/15] | +2.23 | +0.00 | 377/1/1 | 0 | 2.72/3.08, 0.35 |
| nom_ff_n40C_3v60 | +29.09 [0/170] | +22.73 [0/150] | +22.91 [0/9] | +17.92 [0/15] | +0.44 | +0.00 | 0/1/1 | 0 | 0.84/0.95, 0.11 |
| min_ff_n40C_3v60 | +29.24 [0/170] | +22.87 [0/150] | +23.12 [0/9] | +18.02 [0/15] | +0.44 | +0.00 | 0/1/1 | 0 | 0.83/0.93, 0.11 |
| max_ff_n40C_3v60 | +28.90 [0/170] | +22.57 [0/150] | +22.66 [0/9] | +17.81 [0/15] | +0.44 | +0.00 | 0/1/1 | 0 | 0.85/0.96, 0.12 |

Setup TNS (ns) per group, worst corner:

- reg2reg: +0.000
- in2reg: +0.000
- reg2out: +0.000
- in2out: +0.000

Critical paths (setup) at the worst corner per group:

- reg2reg: +1.721 ns @ max_ss_125C_3v00: `_1980_` → `_1979_`
- in2reg: +0.340 ns @ max_ss_125C_3v00: `uio_in[0]` → `_1971_`
- reg2out: +1.283 ns @ max_ss_125C_3v00: `_1978_` → `uo_out[0]`
- in2out: +3.898 ns @ max_ss_125C_3v00: `uio_in[1]` → `uo_out[0]`
