from pathlib import Path
import subprocess
import sys

def test_archived_development_replay():
    subprocess.run([sys.executable,str(Path(__file__).with_name("run.py"))],check=True)
