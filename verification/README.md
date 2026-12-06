# Verification summary: 8-bit Custom CPU with TinyVGA (`tt_um_theovoltsis_cpu`)

GF180MCU (`gf180mcuD`, `gf180mcu_fd_sc_mcu7t5v0`), Tiny Tapeout TTGF26c, 1x1 tile, **25.175 MHz**.
Local sign-off (DUTh-FET Lab, 2026-12-07): **CONDITIONAL GO**. Verified design commit: `e7a52cf1100ee8737ff19262b7888dd6f4539e1c`
(this publication commit adds documentation only).

| Check | Result |
|---|---|
| RTL vs original student RTL | byte-identical (no functional modification) |
| Synthesis / place & route (LibreLane 3.0.14, as used by `tt-gds-action@ttgf26c`) | PASS: 1330 logic cells, 86 % utilisation |
| Setup timing, all 9 corners (TT/SS/FF × nom/min/max RC) | worst +0.34 ns (reg→reg +1.72 ns, in→reg +0.34 ns, reg→out +1.28 ns, in→out +3.90 ns) |
| Hold timing, all corners | worst +0.44 ns |
| DRC / LVS / antenna | clean (route DRC 0, Magic DRC 0, LVS 0, antenna 0) |
| Official Tiny Tapeout precheck (local) | 13/13 PASS (incl. GF180 KLayout DRC) |
| RTL simulation (student cocotb tests) | PASS |
| Gate-level simulation (GF180 cells) | PASS |
| Formal equivalence RTL ↔ final netlist (Yosys) | proven 194/194 |
| Datasheet | [datasheet.pdf](datasheet.pdf) |

Files: `STA_AUDIT.md` (path groups per corner, DRV, clock skew), `IO_REQUIREMENTS.md` (external setup/hold per pin),
`precheck_results.md`, `*_results.xml` (cocotb), `supplemental_tests/` (focused sign-off tests, where used),
`VERIFY_local.md` (local run record; paths refer to the verification workstation).

Official GitHub Actions results for the published commit are shown in the repository's **Actions** tab.

**Operating conditions:** Clock 25.175 MHz (VGA). The RAM is not reset: the documented start-up/RAM-initialisation procedure is required before Program mode; Live-mode opcodes execute on every clock. See OPERATING_CONDITIONS.md and docs/info.md.
