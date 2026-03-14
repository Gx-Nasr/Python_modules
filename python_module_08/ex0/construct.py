import sys   # to access system-specific parameters and functions  # sys
import os    # to work with file paths and operating system functions  # os
import site  # to get information about package installation paths  # site

# Check if Python is running in a virtual environment
if sys.prefix == sys.base_prefix:  # global env?
    # If the prefixes are the same, no virtual environment is active
    print("MATRIX STATUS: You're still plugged in\n")  # status
    # Show the full path to the Python executable
    print(f"Current Python: {os.path.realpath(sys.executable)}")  # python path
    print("Virtual Environment: None detected\n")  # no venv

    # Warning: any packages installed will affect the global system
    print("WARNING: You're in the global environment!")  # warning
    print("The machines can see everything you install.\n")  # risk

    # Instructions to create and activate a virtual environment
    print("To enter the construct, run:")  # guide
    print("python -m venv matrix_env")  # create venv
    print("source matrix_env/bin/activate # On Unix")  # activate Unix
    print("matrix_env")  # venv folder
    print("Scripts")  # Windows folder
    print("activate # On Windows\n")  # activate Windows

    print("Then run this program again.")  # rerun
else:  # venv active
    # If the prefixes differ, a virtual environment is active
    print("MATRIX STATUS: Welcome to the construct\n")  # status

    # Show the current Python executable path
    print(f"Current Python: {sys.executable}")  # python path
    print(f"Virtual Environment: {os.path.basename(sys.prefix)}")  # venv active
    print(f"Environment Path: {sys.prefix}\n")  # venv path

    # Success message: safe to install packages without affecting global Python
    print("SUCCESS: You're in an isolated environment!")  # success
    print("Safe to install packages without affecting")  # safe install
    print("the global system.\n")  # safe install cont.

    # Show where packages will be installed in this environment
    print("Package installation path:")  # show path
    print(site.getsitepackages()[0])  # path
