"""Run the RC1 archive-integrity gate in root pytest."""
import pathlib
import subprocess
import sys

def test_rc1_archive_integrity():
    subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("verify_rc1.py"))], check=True)
