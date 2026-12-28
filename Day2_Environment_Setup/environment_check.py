import platform
import shutil
import subprocess
import sys

print("Python version:", sys.version.split()[0])
print("Operating system:", platform.platform())

git_path = shutil.which("git")
if git_path:
    result = subprocess.run(["git", "--version"], capture_output=True, text=True)
    print("Git:", result.stdout.strip())
else:
    print("Git was not found. Install Git and reopen your terminal.")

try:
    import jupyter
    print("Jupyter package: available")
except ImportError:
    print("Jupyter package: not detected in this Python environment.")
    print("If required, install with: python -m pip install notebook")
