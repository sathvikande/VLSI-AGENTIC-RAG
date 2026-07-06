import repair_assistant  # Import the tool we just created

def main_agent_loop():
    # 1. Run simulation
    success = run_verification()
    
    if not success:
        # 2. If it fails, use RAG to find the fix
        log_content = read_simulation_log()
        proposed_code = my_rag_agent.generate_fix(log_content)
        
        # 3. Use the tool to apply the fix safely
        repair_assistant.apply_user_defined_fix("sync_counter.sv", proposed_code)
