import sys

print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")

id_str = input("Input Stream active. Enter archivist ID: ")
st_report = input("Input Stream active. Enter status report: ")

print("")

sys.stdout.write("{[}STANDARD{]} Archive status from"
                 f" {id_str}: {st_report}\n")

sys.stderr.write("{[}ALERT{]} System diagnostic: Communication"
                 " channels verified\n")

sys.stdout.write("{[}STANDARD{]} Data transmission complete\n")

print("Three-channel communication test successful.")
