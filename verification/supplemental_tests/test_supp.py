# Supplemental verification (DUTh TTGF26c migration): VGA 640x480@60 timing and colour mapping.
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, Timer, FallingEdge

def uio(opcode, vga, live): return ((opcode & 0xF) << 3) | ((vga & 1) << 1) | (live & 1)

async def setup(dut):
    cocotb.start_soon(Clock(dut.clk, 39.722, unit="ns").start())
    dut.ena.value = 1; dut.ui_in.value = 0; dut.uio_in.value = 0; dut.rst_n.value = 0
    await ClockCycles(dut.clk, 5)

@cocotb.test()
async def test_vga_timing_and_mapping(dut):
    await setup(dut)
    # load acc = 0xA5 in live mode, then hold it (HLT opcode in live mode does not modify acc)
    dut.rst_n.value = 1
    await FallingEdge(dut.clk)
    dut.ui_in.value = 0xA5; dut.uio_in.value = uio(0x5, 0, 1)
    await FallingEdge(dut.clk)
    dut.uio_in.value = uio(0xF, 0, 1)
    await FallingEdge(dut.clk)
    assert int(dut.uo_out.value) == 0xA5, f"acc load failed {int(dut.uo_out.value):#x}"
    assert int(dut.uio_oe.value) == 0x80
    # hold reset again so the VGA counters start from a known origin, keep acc? reset clears acc -> instead align on hsync
    dut.uio_in.value = uio(0xF, 1, 1)
    # sample every cycle for 3 lines, record hsync
    hs = []
    for _ in range(2400):
        await FallingEdge(dut.clk)
        hs.append((int(dut.uo_out.value) >> 7) & 1)
    falls = [i for i in range(1, len(hs)) if hs[i-1] == 1 and hs[i] == 0]
    rises = [i for i in range(1, len(hs)) if hs[i-1] == 0 and hs[i] == 1]
    assert len(falls) >= 2, f"hsync falls {falls}"
    assert falls[1] - falls[0] == 800, f"hsync period {falls[1]-falls[0]} != 800"
    r = [x for x in rises if x > falls[0]][0]
    assert r - falls[0] == 96, f"hsync pulse {r-falls[0]} != 96"
    # line structure relative to hsync fall (h=656): active video h=0..639 => blanking from h=640
    f0 = falls[0]
    # vsync: sample once per line at h = 700 (inside hsync pulse; outside active video) for 1100 lines
    await ClockCycles(dut.clk, (falls[1] + 44 - len(hs)) % 800 + 800)
    vs = []
    for _ in range(1100):
        v = int(dut.uo_out.value)
        assert (v & 0x77) == 0, f"RGB must be 0 in blanking, got {v:#x}"
        vs.append((v >> 3) & 1)
        await ClockCycles(dut.clk, 800)
    vf = [i for i in range(1, len(vs)) if vs[i-1] == 1 and vs[i] == 0]
    vr = [i for i in range(1, len(vs)) if vs[i-1] == 0 and vs[i] == 1]
    assert len(vf) >= 2 and vf[1] - vf[0] == 525, f"vsync period lines {vf}"
    assert [x for x in vr if x > vf[0]][0] - vf[0] == 2, "vsync pulse != 2 lines"
    # now go to line v=200 (inside acc-bit boxes): vsync fall is at v=490 -> v=200 is 235 lines after next fall
    # we are at line index len(vs) relative; compute lines since last vsync fall
    lines_since = len(vs) - vf[-1]                      # current line = 490 + lines_since (mod 525)
    cur_v = (490 + lines_since) % 525
    await ClockCycles(dut.clk, ((200 - cur_v) % 525) * 800)   # now at v=200, h=700
    # walk to h=0 of next line? stay on v=200: go back is impossible; move +100 cycles -> h=0 of v=201
    await ClockCycles(dut.clk, 100)                      # h=0, v=201
    def rgb(v): return {"R": ((v >> 4) & 1) | ((v & 1) << 1), "G": ((v >> 5) & 1) | (((v >> 1) & 1) << 1), "B": ((v >> 6) & 1) | (((v >> 2) & 1) << 1)}
    acc = 0xA5
    for bit in range(8):
        h = 64 * (bit + 1) + 8
        # sample at h (cell for acc[7-bit])
        await ClockCycles(dut.clk, h - (64 * bit + 8) if bit else h)
        c = rgb(int(dut.uo_out.value))
        exp = 3 if (acc >> (7 - bit)) & 1 else 1
        assert c == {"R": exp, "G": exp, "B": exp}, f"cell acc[{7-bit}] at h={h}: {c} expected {exp}"
    # background inside active area outside boxes (h=600): overflow=0 -> B=01, R=G=0
    await ClockCycles(dut.clk, 600 - (64 * 8 + 8))
    assert rgb(int(dut.uo_out.value)) == {"R": 0, "G": 0, "B": 1}, "background colour"
    dut._log.info("VGA 800x525 timing, sync pulses, blanking and acc bit mapping OK")
