# External I/O timing requirements: tt_um_theovoltsis_cpu (clock period 39.722 ns)

Setup req = how long before the capturing rising clk edge (at the tile pin) the input must be stable; hold req = how long after (negative = may change before the edge). Values are worst over 9 corners; also shown for TT.

| Input | Setup req worst (ns) [corner] | Setup req TT (ns) | Hold req worst (ns) | Setup endpoint |
|---|---|---|---|---|
| ena | 16.86 [max_ss_125C_3v00] | 12.61 | -9.27 | uio_oe[3] |
| rst_n | 22.03 [max_ss_125C_3v00] | 11.05 | -1.67 | _2003_/RN |
| ui_in[0] | 28.67 [max_ss_125C_3v00] | 14.23 | -0.93 | _1977_/D |
| ui_in[1] | 28.49 [max_ss_125C_3v00] | 14.05 | -0.73 | _1979_/D |
| ui_in[2] | 25.55 [max_ss_125C_3v00] | 12.83 | -0.91 | _1979_/D |
| ui_in[3] | 29.09 [max_ss_125C_3v00] | 14.33 | -1.18 | _1979_/D |
| ui_in[4] | 15.06 [max_ss_125C_3v00] | 7.54 | -0.90 | _1979_/D |
| ui_in[5] | 14.96 [max_ss_125C_3v00] | 7.46 | -0.91 | _1979_/D |
| ui_in[6] | 11.66 [max_ss_125C_3v00] | 5.79 | -0.79 | _1971_/D |
| ui_in[7] | 10.19 [max_ss_125C_3v00] | 5.06 | -0.67 | _1971_/D |
| uio_in[0] | 31.44 [max_ss_125C_3v00] | 15.84 | -0.41 | _1971_/D |
| uio_in[1] | 27.88 [max_ss_125C_3v00] | 18.09 | -8.95 | uo_out[0] |
| uio_in[2] | unconnected / no register path | | | |
| uio_in[3] | 19.66 [max_ss_125C_3v00] | 9.84 | -0.93 | _1975_/D |
| uio_in[4] | 18.35 [max_ss_125C_3v00] | 9.06 | -1.03 | _1971_/D |
| uio_in[5] | 21.53 [max_ss_125C_3v00] | 10.70 | -0.72 | _1971_/D |
| uio_in[6] | 18.13 [max_ss_125C_3v00] | 9.07 | -0.10 | _1971_/D |
| uio_in[7] | unconnected / no register path | | | |

| Output | clk→out max (ns, worst corner) | clk→out min (ns, best corner) |
|---|---|---|
| uio_oe[0] | 6.65 | 1.33 |
| uio_oe[1] | 8.90 | 1.90 |
| uio_oe[2] | 8.90 | 1.90 |
| uio_oe[3] | 8.92 | 1.90 |
| uio_oe[4] | 8.91 | 1.90 |
| uio_oe[5] | 8.90 | 1.90 |
| uio_oe[6] | 8.90 | 1.90 |
| uio_oe[7] | comb./none |  |
| uio_out[0] | comb./none |  |
| uio_out[1] | comb./none |  |
| uio_out[2] | comb./none |  |
| uio_out[3] | comb./none |  |
| uio_out[4] | comb./none |  |
| uio_out[5] | comb./none |  |
| uio_out[6] | comb./none |  |
| uio_out[7] | 7.65 | 1.55 |
| uo_out[0] | 30.49 | 2.08 |
| uo_out[1] | 29.30 | 2.33 |
| uo_out[2] | 29.27 | 2.33 |
| uo_out[3] | 19.50 | 2.08 |
| uo_out[4] | 20.93 | 2.58 |
| uo_out[5] | 19.12 | 1.01 |
| uo_out[6] | 21.63 | 2.03 |
| uo_out[7] | 15.09 | 1.81 |
