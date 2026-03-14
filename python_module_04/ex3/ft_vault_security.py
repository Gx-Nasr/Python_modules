print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")

print("Initiating secure vault access...")
print("Vault connection established with failsafe protocols\n")

print("SECURE EXTRACTION:")
with open("secure_extraction.txt", "r") as r_file:
    r_content = r_file.read()
    print(r_content)

print()
print("SECURE PRESERVATION:")
with open("secure_preservation.txt", "w") as w_file:
    w_content = ("{[}CLASSIFIED{]} New security protocols archived\n"
                 "Vault automatically sealed upon completion")
    w_file.write(w_content)
    print(w_content)

print("\nAll vault operations completed with maximum security.")
