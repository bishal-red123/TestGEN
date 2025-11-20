import os
from dotenv import load_dotenv
from utils.excel_loader import process_excel_file
from  agents.gemini_agent import generate_test_script

load_dotenv()
OUTPUT_DIR = os.getenv("OUTPUT_DIR", "./generated_tests")

def save_script_to_file(test_id: str, script: str):
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    filename = f"test_{test_id}.py"
    file_path = os.path.join(OUTPUT_DIR, filename)

    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(script)
        print(f"[✓] Script saved: {file_path}")
    except Exception as e:
        print(f"[!] Failed to write script: {e}")
