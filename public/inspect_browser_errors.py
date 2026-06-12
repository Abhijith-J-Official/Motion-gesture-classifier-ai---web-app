import subprocess
import os
import time

log_path = r"C:\Users\abhij\.gemini\antigravity\scratch\gesture-classifier-app\public\browser_debug.log"
if os.path.exists(log_path):
    try:
        os.remove(log_path)
    except:
        pass

# Set environment variable for log file
env = os.environ.copy()
env["CHROME_LOG_FILE"] = log_path
env["MSEDGE_LOG_FILE"] = log_path

# Path to Edge
edge_paths = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    os.path.expandvars(r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"),
    os.path.expandvars(r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe")
]

edge_path = None
for p in edge_paths:
    if os.path.exists(p):
        edge_path = p
        break

print(f"Edge Path: {edge_path}")
if not edge_path:
    print("Edge not found!")
    exit(1)

# Start edge headlessly
cmd = [
    edge_path,
    "--headless",
    "--disable-gpu",
    "--enable-logging",
    "--v=1",
    "http://localhost:8082"
]

print("Starting Edge...")
proc = subprocess.Popen(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
time.sleep(8)
print("Terminating Edge...")
proc.terminate()
try:
    proc.wait(timeout=3)
except Exception:
    proc.kill()

print("Log exists:", os.path.exists(log_path))
if os.path.exists(log_path):
    with open(log_path, 'r', encoding='utf-8', errors='ignore') as f:
        print("--- BROWSER LOGS ---")
        lines = f.readlines()
        for line in lines:
            if "CONSOLE" in line or "error" in line.lower() or "exception" in line.lower() or "fail" in line.lower():
                print(line.strip())
        print("--------------------")
else:
    # Try looking in default user data dir
    # usually: %LOCALAPPDATA%\Microsoft\Edge\User Data\edge_debug.log
    default_log = os.path.join(os.environ.get("LOCALAPPDATA", ""), r"Microsoft\Edge\User Data\edge_debug.log")
    print("Default log path:", default_log)
    if os.path.exists(default_log):
        print("Default log exists!")
        with open(default_log, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
            for line in lines[-50:]:
                print(line.strip())
