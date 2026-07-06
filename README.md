# VLSI-AGENTIC-RAG

# Agentic VLSI Verification System

## Overview
A privacy-focused RAG pipeline for secure RTL verification. 
- **RAG Brain:** `data/` folder (Ingest/Query logic).
- **Verification Engine:** `verification_env/` folder (Cocotb + Verilator).

# Local RAG-Based VLSI Verification Framework

## Overview
This project establishes a secure, local-first pipeline for VLSI verification. By separating the RAG-based knowledge retrieval system from the hardware simulation environment, it allows for automated log analysis and RTL verification without exposing proprietary IP to cloud-based AI services.

## Directory Structure & Logic
The repository is divided into two core modules:

### 1. The RAG Brain (`data/`)
Handles the semantic processing of documentation and codebases.
* **`ingest.py`**: Responsible for the ETL (Extract, Transform, Load) process. It chunks your SystemVerilog files, specifications, and textbooks into manageable segments, converts them into vector embeddings, and stores them in a local ChromaDB vector database.
* **`query.py`**: Acts as the interface for the local LLM. It performs semantic similarity searches against the vector database to fetch relevant context and generates accurate, context-aware responses to engineering queries.

### 2. The Verification Engine (`verification_env/`)
Manages the hardware execution and interactive patching.
* **`sync_counter.sv`**: The synthesizable RTL design under test.
* **`test_counter.py`**: The Cocotb-based Python testbench that drives stimulus and checks assertions.
* **`Makefile`**: Configures the Verilator simulation environment and links the Python test modules.
* **`repair_assistant.py`**: A dedicated utility tool that handles file operations. It provides a secure gate for patching code by creating automatic backups (`.bak`) before applying any modifications proposed by the RAG system.
* **`controller.py`**: Manages the interaction between the simulation log outputs and the RAG query function to automate bug identification.

## Workflow Execution
1. **Environment Setup**: Activate the virtual environment:
   ```bash
   source venv_cocotb/bin/activate
## Why Local-First?
By keeping LLM operations local, we ensure 100% IP security for sensitive semiconductor designs.
