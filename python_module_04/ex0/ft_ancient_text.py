print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")

file_name = "ancient_fragment.txt"
try:
    print(f"Accessing Storage Vault: {file_name}")
    print("Connection established...")
    print()

    o_file = open(file_name, "r")
    file_content = o_file.read()
    o_file.close()

    print(file_content)
    print()

except FileNotFoundError:
    print("ERROR: Storage vault not found. Run data generator first.")

print("Data recovery complete. Storage unit disconnected.")
