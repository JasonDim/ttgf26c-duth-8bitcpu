# Authors and attribution

## Original student designers and authors
**8-bit Custom CPU with TinyVGA** (`tt_um_theovoltsis_cpu`) was originally designed and developed by students of the
Integrated Circuit Design course at the Democritus University of Thrace (DUTh), Greece:

- Theodoros Voltsis

Source of the names: info.yaml: "Theodoros Voltsis".

GitHub accounts of the original authors (taken from the original repository and its commit history):
- [@thvoltsis](https://github.com/thvoltsis): repository owner and author of all original commits

## Original repository
- Original repository: **[thvoltsis/8bitcpu-v1](https://github.com/thvoltsis/8bitcpu-v1)** (owner: [@thvoltsis](https://github.com/thvoltsis))
- Original commit that this adaptation is based on: `6c3503d101b90e18424afa98050c2098826ddf58`
- Original contribution: 8-bit Von Neumann CPU with signed ALU, 16-byte RAM, Live/Program modes, TinyVGA output and custom thv_art artwork macro; cocotb testbench and technical report.

The original design, RTL, testbenches, documentation and all intellectual contributions belong to the credited student
authors. The complete original Git history, with the students' genuine commit authorship, is preserved in this repository.
The original repository was created from the Tiny Tapeout template; template commits by its authors (Tiny Tapeout)
are part of the preserved history where present.

## GF180MCU / TTGF26c adaptation
- GF180MCU (`gf180mcuD`) technology migration for the Tiny Tapeout TTGF26c shuttle, physical implementation (LibreLane),
  timing closure and verification: **Iason Dimopoulos**, DUTh-FET Lab, Democritus University of Thrace (DUTh).
- The student RTL was preserved without functional modifications (byte-identical to the original commit).
- Final operating frequency: **25.175 MHz**; one 1x1 GF180 tile. Local sign-off status: **CONDITIONAL GO**.

## Institutional context
DUTh-FET Lab, Democritus University of Thrace (DUTh), Greece: Integrated Circuit Design course,
IEEE-sponsored open-silicon educational fabrication programme (Tiny Tapeout TTGF26c).

## Licence and modifications
The original project is licensed under the Apache License 2.0 (see `LICENSE`, unchanged). All original copyright and
licence notices are preserved. In accordance with Apache-2.0 section 4(b), the following files were modified (or added)
by Iason Dimopoulos for the GF180MCU/TTGF26c adaptation (commit `e7a52cf`; see the Git history for details):

- `.devcontainer/Dockerfile`
- `.github/workflows/docs.yaml`
- `.github/workflows/fpga.yaml`
- `.github/workflows/gds.yaml`
- `.github/workflows/test.yaml`
- `README.md`
- `docs/info.md`
- `info.yaml`
- `macros/gf180/thv_art.gds`
- `macros/gf180/thv_art.lef`
- `src/config.json`
- `test/Makefile`
- `test/requirements.txt`
- `test/test.py`
- `AUTHORS.md`, the attribution section of `README.md`, `verification/`, `OPERATING_CONDITIONS.md` (publication documentation)
