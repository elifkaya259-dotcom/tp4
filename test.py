import sys
import subprocess

# If you want to install matplotlib from within a Python script, use:

subprocess.check_call([sys.executable, "-m", "pip", "install", "matplotlib"])