import os

def analyze_simulation_log(log_path: str):
    """
    Use this tool when a simulation fails. 
    It reads the log, extracts error lines, and returns them for analysis.
    """
    if not os.path.exists(log_path):
        return "Error: Log file not found."
    
    with open(log_path, 'r') as f:
        lines = f.readlines()
        # Get the last 50 lines where errors usually appear
        last_50 = lines[-50:]
        return "".join(last_50)
