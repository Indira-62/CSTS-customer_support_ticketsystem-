import subprocess
import webbrowser
import os
import sys

def start_system():
    # 1. Run Tests
    print("--- Running Automated Tests ---")
    # Using python -m pytest ensures the backend folder is in the path
    test_result = subprocess.run([sys.executable, "-m", "pytest", "backend/test_main.py"])
    
    if test_result.returncode != 0:
        print("\n[ERROR] Tests failed! Please fix your code before launching.")
        return

    # 2. Get the path to index.html (Assumes it's in the root folder)
    index_path = "file://" + os.path.realpath("index.html")
    print(f"--- Launching Browser: {index_path} ---")
    webbrowser.open(index_path)

    # 3. Start Backend
    print("--- Starting FastAPI Server ---")
    try:
        # 'backend.main:app' tells uvicorn to look inside the backend folder
        subprocess.run(["uvicorn", "backend.main:app", "--reload", "--port", "8081"])
    except KeyboardInterrupt:
        print("\nSystem stopped by user.")

if __name__ == "__main__":
    start_system()