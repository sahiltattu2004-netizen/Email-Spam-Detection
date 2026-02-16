import subprocess
import time
import webbrowser
import os
import signal
import sys

def run_project():
    print("Starting Email Spam Detection Project...")

    # Get the current directory (project root)
    project_root = os.path.dirname(os.path.abspath(__file__))
    frontend_dir = os.path.join(project_root, "frontend")

    # Start Backend
    print("🚀 Starting Backend (FastAPI)...")
    backend_process = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "backend.main:app", "--reload"],
        cwd=project_root
    )

    # Start Frontend
    print("🌐 Starting Frontend (HTTP Server)...")
    frontend_process = subprocess.Popen(
        [sys.executable, "-m", "http.server", "3000", "--directory", frontend_dir],
        cwd=project_root
    )

    # Open Browser
    print("✨ Opening Browser...")
    time.sleep(2) # Give servers a moment to start
    webbrowser.open("http://localhost:3000")

    print("\n✅ Project is running!")
    print("   Backend: http://localhost:8000")
    print("   Frontend: http://localhost:3000")
    print("\nPress Ctrl+C to stop.")

    try:
        # Keep the script running to monitor processes
        backend_process.wait()
        frontend_process.wait()
    except KeyboardInterrupt:
        print("\n🛑 Stopping servers...")
        backend_process.terminate()
        frontend_process.terminate()
        sys.exit(0)

if __name__ == "__main__":
    run_project()
