import os
import subprocess
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

SCRIPTS_DIR = os.getenv("OUTPUT_DIR", "./generated_tests")
REPORT_DIR = os.getenv("REPORT_DIR", "./reports/logs")
SCREENSHOT_DIR=os.getenv("SCREENSHOT_DIR", "./reports/screenshots")

if not os.path.exists(REPORT_DIR):
    os.makedirs(REPORT_DIR)
if not os.path.exists(SCREENSHOT_DIR):
    os.makedirs(SCREENSHOT_DIR)

def run_test_scripts():
    results = []
    for file in os.listdir(SCRIPTS_DIR):
        if file.endswith(".py"):
            script_path = os.path.join(SCRIPTS_DIR, file)
            test_id = file.replace("test_", "").replace(".py", "")

            print(f"⏳ Running {file}...")
            try:
                # Run the script and capture output/errors
                completed = subprocess.run(
                    ["python", script_path],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    timeout=60
                )

                status = "PASS" if completed.returncode == 0 else "FAIL"
                results.append({
                    "test_id": test_id,
                    "status": status,
                    "stdout": completed.stdout,
                    "stderr": completed.stderr,
                })

                print(f"[{status}] {file}")

            except Exception as e:
                screenshot_path = os.path.join(SCREENSHOT_DIR, f"test_{test_id}.png")
                screenshot_exists = os.path.exists(screenshot_path)
                results.append({
                    "test_id": test_id,
                    "status": "ERROR",
                    "stderr": str(e),
                    "stdout": "",
                    "screenshot": screenshot_path if screenshot_exists else "",
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
                print(f"[ERROR] {file} - {e}")

    save_logs(results)
    return results

def save_logs(results):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    log_file = os.path.join(REPORT_DIR, f"test_log_{timestamp}.txt")
    
    with open(log_file, "w", encoding="utf-8") as f:
        for result in results:
            f.write(f"Test ID: {result['test_id']}\n")
            f.write(f"Status: {result['status']}\n")
            f.write("STDOUT:\n")
            f.write(result.get("stdout", "") + "\n")
            f.write("STDERR:\n")
            f.write(result.get("stderr", "") + "\n")
            f.write("=" * 40 + "\n")

    print(f"\n✅ All test results saved to {log_file}")


if __name__ == "__main__":
    run_test_scripts()
