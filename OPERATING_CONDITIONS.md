# REQUIRED OPERATING CONDITIONS: 8-bit CPU (tt_um_theovoltsis_cpu), TTGF26c

Classification: **CONDITIONAL GO**. The chip operates reliably **only** if this procedure is followed.
It is also in `docs/info.md` ("Start-up and initialisation"), and it is verified at RTL (50 random power-up RAM
contents) and with four-state GF180 gate-level simulation (every RAM bit unknown).

Clock: **25.175 MHz** (VGA). Timing closes at all 9 GF180 corners.

## RAM initialisation (the 16-byte RAM is NOT reset; its contents are random at power-up)
1. Set Live mode (`uio_in[0] = 1`) and opcode NOP (`1101` on `uio_in[6:3]`), then hold `rst_n` low for at least 2 clocks.
2. Write **all 16 addresses** (0–15) with `LOAD value` (`0101`) followed by `STORE address` (`0110`).
   - Address 0 must hold `0x00` (CLR). Start the program at address 1.
   - Fill unused addresses with `0xF0` (HALT).
3. Set opcode NOP. Hold `rst_n` low, switch to Program mode (`uio_in[0] = 0`), then release `rst_n`.

Without step 2, Program mode executes random instructions.

## Driving the inputs
- Live mode executes the applied opcode on **every** clock edge. With a free-running clock, use only `LOAD`,
  `STORE` and `NOP` (`AND`/`OR` with the same data are also safe). Use the single-step (manual) clock for
  `ADD`/`SUB`/`INC`/`DEC`/shifts in Live mode.
- Change one input group at a time (data/address, opcode, mode). Return to NOP before changing data or address.
- Inputs must be stable about 38 ns before the capturing clock edge (worst corner). Change them at least
  2 clocks before use, or use single-step clocking.
