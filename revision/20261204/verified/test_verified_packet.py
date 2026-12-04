"""Exercise the original verified revision packet during root pytest."""
import pathlib
import subprocess
import sys

def test_verified_revision_packet():
    subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("run.py"))], check=True)
