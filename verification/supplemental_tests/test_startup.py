# CPU start-up / initialisation verification (DUTh TTGF26c sign-off).
# Gate level: four-state simulation, all flops (incl. 16x8 RAM) start at X = every possible power-up content.
# RTL: RAM additionally randomised with many seeds. Checks that the documented procedure gives deterministic,
# X-free operation, and characterises behaviour without it.
import os, random
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge, Timer

GL = os.environ.get("GATES") == "yes"
NOP, LOAD, STORE, ADD, SUB, INC, JZ, JMP, HLT, CLR = 0xD, 0x5, 0x6, 0x1, 0x2, 0x3, 0xE, 0xD, 0xF, 0x0

def uio(op, vga=0, live=1): return ((op & 0xF) << 3) | ((vga & 1) << 1) | (live & 1)
def resolved(sig): return sig.value.is_resolvable
async def cyc(dut, n=1):
    for _ in range(n): await FallingEdge(dut.clk)

async def start(dut):
    cocotb.start_soon(Clock(dut.clk, 39.722, unit="ns").start())
    dut.ena.value = 1; dut.ui_in.value = 0; dut.uio_in.value = uio(NOP); dut.rst_n.value = 1
    await Timer(1, unit="ns")

async def reset(dut, live=1):
    dut.rst_n.value = 0; dut.uio_in.value = uio(NOP, live=live); await cyc(dut, 3); dut.rst_n.value = 1; await cyc(dut, 1)

async def live_hold(dut, op, data, n=3):
    """Documented live protocol: data first (opcode NOP), then opcode for n cycles, then back to NOP."""
    dut.uio_in.value = uio(NOP); dut.ui_in.value = data & 0xFF; await cyc(dut, 2)
    dut.uio_in.value = uio(op); await cyc(dut, n)
    dut.uio_in.value = uio(NOP); await cyc(dut, 2)

async def program_ram(dut, image):
    """Documented procedure: write ALL 16 addresses with LOAD/STORE (idempotent, may be held)."""
    for a in range(16):
        await live_hold(dut, LOAD, image[a]); await live_hold(dut, STORE, a)

def acc(dut): return int(dut.uo_out.value)

async def run_program(dut, cycles):
    dut.uio_in.value = uio(NOP, live=1); await cyc(dut, 1)
    # documented: enter program mode while reset is held, then release reset
    dut.rst_n.value = 0; dut.uio_in.value = uio(NOP, live=0); await cyc(dut, 3)
    dut.rst_n.value = 1; await cyc(dut, cycles)

# program: 0: CLR (0x00, protects against reset-release skew)  1: LOAD [12]  2: ADD [13]  3: SUB [14]
#          4: JZ 7  5: INC  6: HLT  7: LOAD [15]  8: HLT ; data 12:=10 13:=5 14:=15 15:=42 ; unused = HLT
def image_a():
    m = [0xF0] * 16
    m[0:9] = [0x00, 0x5C, 0x1D, 0x2E, 0xE7, 0x30, 0xF0, 0x5F, 0xF0]
    m[12], m[13], m[14], m[15] = 10, 5, 15, 42
    return m
# program B: 0: CLR 1: LOAD [10] 2: ADD [11] 3: STORE 12 4: ADD [12] 5: HLT ; 10:=-3 (0xFD) 11:=7 => 4, then 8
def image_b():
    m = [0xF0] * 16
    m[0:6] = [0x00, 0x5A, 0x1B, 0x6C, 0x1C, 0xF0]; m[10], m[11] = 0xFD, 7
    return m

@cocotb.test()
async def test_powerup_live_deterministic(dut):
    """Power-up with unknown RAM: reset in Live mode gives acc=0, live ops deterministic, no X on any output."""
    await start(dut)
    await reset(dut, live=1)
    assert resolved(dut.uo_out) and acc(dut) == 0, f"acc after reset in live mode: {dut.uo_out.value}"
    assert int(dut.uio_oe.value) == 0x80 and resolved(dut.uio_out)
    await live_hold(dut, LOAD, 0x7F, n=5)   # held LOAD idempotent
    assert acc(dut) == 0x7F
    await live_hold(dut, STORE, 3, n=5)     # held STORE idempotent
    await live_hold(dut, LOAD, 0x00); assert acc(dut) == 0
    dut.uio_in.value = uio(NOP, vga=1); await cyc(dut, 900)
    assert resolved(dut.uo_out), f"VGA output not resolved with uninitialised RAM: {dut.uo_out.value}"

@cocotb.test()
async def test_program_mode_without_init_is_undefined(dut):
    """Characterisation: Program mode with uninitialised RAM is NOT deterministic (X at GL / content-dependent)."""
    await start(dut); await reset(dut, live=1)
    await run_program(dut, 20)
    if GL:
        assert not resolved(dut.uo_out), "expected X: program executed from uninitialised RAM"
        dut._log.info(f"as expected, acc = {dut.uo_out.value} (unknown) without RAM initialisation")
    else:
        dut._log.info(f"RTL acc without init = {dut.uo_out.value}")

@cocotb.test()
async def test_documented_init_procedure(dut):
    """Reset (live) -> write all 16 addresses -> program mode under reset -> deterministic result, no X, repeated."""
    await start(dut)
    for rnd in range(3):
        img = image_a() if rnd % 2 == 0 else image_b()
        exp = 42 if rnd % 2 == 0 else 8
        await reset(dut, live=1)
        await program_ram(dut, img)
        await run_program(dut, 60)
        assert resolved(dut.uo_out), f"round {rnd}: X in acc {dut.uo_out.value}"
        assert acc(dut) == exp, f"round {rnd}: acc={acc(dut)} expected {exp}"
        assert resolved(dut.uio_out) and (int(dut.uio_out.value) & 0x7F) == 0
        # VGA in program mode (HLT): sync running, all outputs resolved
        dut.uio_in.value = uio(NOP, vga=1, live=0); await cyc(dut, 1700)
        assert resolved(dut.uo_out)
        # reset while in program mode restarts at pc=0 deterministically
        dut.uio_in.value = uio(NOP, vga=0, live=0)
        dut.rst_n.value = 0; await cyc(dut, 3); dut.rst_n.value = 1; await cyc(dut, 60)
        assert resolved(dut.uo_out) and acc(dut) == exp, f"round {rnd}: re-run after reset in program mode acc={dut.uo_out.value}"
        # program -> live transition: live NOP keeps acc, live LOAD works
        dut.uio_in.value = uio(NOP, live=1); await cyc(dut, 3)
        assert acc(dut) == exp
        await live_hold(dut, LOAD, 0x11); assert acc(dut) == 0x11

@cocotb.test(skip=GL)
async def test_random_ram_contents(dut):
    """RTL: random power-up RAM contents (50 seeds): procedure result independent of initial contents."""
    await start(dut)
    mem = dut.user_project.u_ram.memory
    for seed in range(50):
        rng = random.Random(seed)
        for a in range(16): mem[a].value = rng.randrange(256)
        dut.user_project.u_controler.instruction_reg.value = rng.randrange(256)
        dut.user_project.u_controler.pc.value = rng.randrange(16)
        await reset(dut, live=1)
        assert acc(dut) == 0
        await program_ram(dut, image_a()); await run_program(dut, 60)
        assert acc(dut) == 42, f"seed {seed}: acc={acc(dut)}"
