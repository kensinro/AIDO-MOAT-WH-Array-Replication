"""CUT26: validate archived MR packet identities and execute verified regression.
Archive integrity is not reproduction of all underlying experiments.
"""
import hashlib
import json
import pathlib
import subprocess
import sys
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
ARCHIVES = HERE.parent / "20261203"

def verify():
    manifest = json.loads((ARCHIVES / "manifest.json").read_text())
    rows = manifest["files"]
    expected = {row["file"] for row in rows}
    actual = {p.name for p in ARCHIVES.glob("*.zip")}
    if len(expected) != len(rows) or actual != expected or len(rows) != 5:
        raise ValueError("Archive inventory mismatch")
    for row in rows:
        path = ARCHIVES / row["file"]
        data = path.read_bytes()
        if len(data) != row["bytes"]:
            raise ValueError(f"Size mismatch: {path.name}")
        if hashlib.sha256(data).hexdigest() != row["sha256"]:
            raise ValueError(f"SHA-256 mismatch: {path.name}")
        with zipfile.ZipFile(path) as z:
            bad = z.testzip()
            if bad is not None:
                raise ValueError(f"ZIP CRC failure: {path.name}: {bad}")
        print(f"PASS archive identity and CRC: {path.name}", flush=True)
    subprocess.run([sys.executable, str(HERE / "verified" / "run.py")], check=True)
    print("PASS: five archived ZIPs + verified sequential packet", flush=True)
    print("Boundary: archived ZIP integrity only; no raw telemetry replay or all-archive experiment rerun.")

if __name__ == "__main__":
    verify()
