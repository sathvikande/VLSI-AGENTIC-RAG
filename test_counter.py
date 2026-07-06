import cocotb
from cocotb.triggers import RisingEdge, Timer
from cocotb.clock import Clock
# ... rest of your code

@cocotb.test()
async def counter_test(dut):
    # Start a clock
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())

    # Reset
    dut.rst_n.value = 0
    dut.en.value = 0
    await RisingEdge(dut.clk)
    dut.rst_n.value = 1
    await RisingEdge(dut.clk) # Wait one more cycle after reset
    
    # Enable and count
    dut.en.value = 1
    # We want to reach 10, so loop 10 times
    for i in range(10):
        await RisingEdge(dut.clk)
        dut._log.info(f"Counter incremented to: {dut.count.value}")

    # Wait for the signal to propagate
    # INTENTIONAL ERROR: Expected 50, but the counter only counts to 10
    # Wait for the signal to propagate
    await Timer(1, units="ns")
    
    # Assert
    assert dut.count.value == 50, f"Expected 50, but got {dut.count.value}"
