import pathlib,hashlib,zipfile,tempfile,subprocess,sys
p=pathlib.Path(__file__).resolve().parent/"evidence.zip"
assert hashlib.sha256(p.read_bytes()).hexdigest()=="1369a700aa534cc15f6104c8dd1fcbfe6ee90044b1a1baaab23f1e1bd0354719"
with tempfile.TemporaryDirectory() as d:
    with zipfile.ZipFile(p) as z:
        for entry in z.infolist():
            if not (pathlib.Path(d)/entry.filename).resolve().is_relative_to(pathlib.Path(d).resolve()): raise RuntimeError("unsafe path")
        z.extractall(d)
    subprocess.run([sys.executable,str(pathlib.Path(d)/"verify.py")],check=True,cwd=d)
