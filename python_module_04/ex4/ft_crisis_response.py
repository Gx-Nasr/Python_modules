def ft_reader(file_name):
    try:

        with open(file_name, "r") as r_file:
            r_file.read()

            print(f"ROUTINE ACCESS: Attempting access to '{file_name}'...")
            print("SUCCESS: Archive recovered - "
                  "``Knowledge preserved for humanity''")

            return "Normal operations resumed\n"

    except FileNotFoundError:
        print(f"CRISIS ALERT: Attempting access to '{file_name}'...")
        print("RESPONSE: Archive not found in storage matrix")
        return "Crisis handled, system stable\n"

    except PermissionError:
        print(f"CRISIS ALERT: Attempting access to '{file_name}'...")
        print("RESPONSE: Security protocols deny access")
        return "Crisis handled, security maintained\n"


print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")

file_name = "lost_archive.txt"
print(f"STATUS: {ft_reader(file_name)}")

file_name = "classified_vault.txt"
print(f"STATUS: {ft_reader(file_name)}")

file_name = "standard_archive.txt"
print(f"STATUS: {ft_reader(file_name)}")

print("All crisis scenarios handled successfully. Archives secure.")
