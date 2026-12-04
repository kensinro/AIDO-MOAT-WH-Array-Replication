"""Extract the fixed R2.4 evidence archive and run its original verifier."""
import argparse, hashlib, pathlib, subprocess, sys, tempfile, zipfile
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("--benchmark", action="store_true")
p.add_argument("--benchmark-out", type=pathlib.Path, default=pathlib.Path("r24_benchmark_replay.json"))
a=p.parse_args()
archive=pathlib.Path(__file__).resolve().parent/"evidence.zip"
assert hashlib.sha256(archive.read_bytes()).hexdigest()=="2b4dda43b0d66255d1ca3ce57cbbdf88a1e49677aa2a65b405e1e248c1eb6c60", "archive hash mismatch"
with tempfile.TemporaryDirectory() as d:
    with zipfile.ZipFile(archive) as z:
        for entry in z.infolist():
            target=(pathlib.Path(d)/entry.filename).resolve()
            if not target.is_relative_to(pathlib.Path(d).resolve()): raise RuntimeError("unsafe path")
        z.extractall(d)
    cmd=[sys.executable,str(pathlib.Path(d)/"verify.py")]
    if a.benchmark: cmd+=["--benchmark","--benchmark-out",str(a.benchmark_out.resolve())]
    subprocess.run(cmd,check=True,cwd=d)
