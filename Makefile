export PYTHONPATH := $(shell pwd):$(PYTHONPATH)
SIM ?= verilator
TOPLEVEL_LANG ?= verilog
VERILOG_SOURCES += $(PWD)/sync_counter.sv
TOPLEVEL = sync_counter
COCOTB_TEST_MODULES = test_counter

include $(shell cocotb-config --makefiles)/Makefile.sim
