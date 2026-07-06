# controller.py
from repair_assistant import apply_user_defined_fix
from query import generate_fix_from_rag # Assuming this is your RAG function

def monitor_and_fix(rtl_file, log_file):
    # 1. Check if the simulation log has errors
    with open(log_file, 'r') as f:
        log_data = f.read()
    
    if "FAIL" in log_data or "AssertionError" in log_data:
        print("Error detected! Querying RAG for fix...")
        
        # 2. Get the fix from your RAG "Brain"
        proposed_code = generate_fix_from_rag(log_data)
        
        # 3. Use your "Hand" to apply it
        apply_user_defined_fix(rtl_file, proposed_code)
    else:
        print("Verification Passed. No fix needed.")

# Trigger this after your 'make' command finishes
