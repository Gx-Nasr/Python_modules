import sys

arg_count = len(sys.argv)
i = 1
print("=== Command Quest ===")
if arg_count < 2:
    print("No arguments provided!")
    print(f"Program name: {sys.argv[0]}")
    print(f"Total arguments: {arg_count}")
else:
    print(f"Program name: {sys.argv[0]}")
    print(f"Arguments received: {arg_count - 1}")
    while i < arg_count:
        print(f"Argument {i}: {sys.argv[i]}")
        i += 1
    print(f"Total arguments: {arg_count}")
