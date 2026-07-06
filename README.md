# VLSI-AGENTIC-RAG

# Agentic VLSI Verification System

## Overview
A privacy-focused RAG pipeline for secure RTL verification. 
- **RAG Brain:** `data/` folder (Ingest/Query logic).
- **Verification Engine:** `verification_env/` folder (Cocotb + Verilator).

## How to use
1. **Setup:** `source venv_cocotb/bin/activate`
2. **Verify:** Run `make SIM=verilator` in `verification_env/`.
3. **Repair:** Run `python3 repair_assistant.py` to patch RTL bugs identified by the RAG agent.

## Why Local-First?
By keeping LLM operations local, we ensure 100% IP security for sensitive semiconductor designs.
