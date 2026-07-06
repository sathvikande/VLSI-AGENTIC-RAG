import shutil

def apply_user_defined_fix(file_path, new_code):
    # 1. Backup
    shutil.copy(file_path, f"{file_path}.bak")
    
    # 2. Show Fix
    print("\n--- AI PROPOSED FIX ---")
    print(new_code)
    
    # 3. Decision
    if input("Apply this fix? (y/n): ").lower() == 'y':
        with open(file_path, 'w') as f:
            f.write(new_code)
        print("Applied.")
    else:
        print("Rejected.")
