print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===")

file_name = "new_discovery.txt"

print(f"Initializing new storage unit: {file_name}")
o_file = open(file_name, "w")

print("Storage unit created successfully...\n")

print("Inscribing preservation data...")
content = ("{[}ENTRY 001{]} New quantum algorithm discovered\n"
           "{[}ENTRY 002{]} Efficiency increased by 347%\n"
           "{[}ENTRY 003{]} Archived by Data Archivist trainee\n")

print(content)
o_file.write(content)
o_file.close()

print("Data inscription complete. Storage unit sealed")
print(f"Archive '{file_name}' ready for long-term preservation.")
