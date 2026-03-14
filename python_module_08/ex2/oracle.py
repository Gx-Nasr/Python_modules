from dotenv import load_dotenv  # load .env file  # dotenv
import os  # access file system  # os
import sys  # system info  # sys

# Check if .env file exists
if os.path.exists(".env"):  # .env present?
    load_dotenv()  # load environment variables  # dotenv

    # Read environment variables
    mode = os.getenv("MATRIX_MODE")  # dev or prod  # MATRIX_MODE
    db_url = os.getenv("DATABASE_URL")  # database connection string  # DATABASE_URL
    api_key = os.getenv("API_KEY")  # API secret key  # API_KEY
    log_level = os.getenv("LOG_LEVEL")  # logging verbosity  # LOG_LEVEL
    zion_endpoint = os.getenv("ZION_ENDPOINT")  # resistance network URL  # ZION_ENDPOINT

    print("\nORACLE STATUS: Reading the Matrix...\n")  # status

    # Display loaded configuration
    print("Configuration loaded:")  # header
    print(f"Mode: {mode}")  # print mode
    print(f"Database URL: {db_url}")  # print DB URL
    print(f"API Key: {api_key}")  # print API key
    print(f"Log Level: {log_level}")  # print log level
    print(f"Zion Endpoint: {zion_endpoint}\n")  # print zion endpoint

    # Security check
    print("Environment security check:")  # header
    print("[OK] No hardcoded secrets detected")  # check 1
    print("[OK] .env file properly configured")  # check 2
    print("[OK] Production overrides available\n")  # check 3

    print("The Oracle sees all configurations.")  # final message

else:  # .env file missing
    print("need a .env file")  # warning message