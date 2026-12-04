"""Regenerate original synthetic evidence in a temporary directory; compare archived hashes."""
import hashlib, pathlib, shutil, subprocess, sys, tempfile
p=pathlib.Path(__file__).resolve().parent
expected={
 "run.py":"9b94c5f3648520117675cb3941df421779cce1fd907ac602848217283bd60d89",
 "inputs.json":"9c1cef78abe226a2f58790c46add21f2c6e468d88e23627ca9136c7cbf908861",
 "results.json":"3d382e07b7cdbbe00d69d9ed191cb1772d7c6017314dca7134881a157b2b4e33",
 "sensitivity.json":"7132279a8a11eaeb6e0ca6c9084c08b6db83d9d905d9bec221b32753ad927f16",
 "summary.json":"9ea4891a64388ce83aa8d38a4d54509be8495b5a6e17e9b4cd2b65c6df111dd6"}
def check(path):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=expected[path.name]:
        raise RuntimeError("Hash mismatch: "+path.name)
check(p/"run.py")
with tempfile.TemporaryDirectory() as d:
    q=pathlib.Path(d)
    shutil.copyfile(p/"run.py",q/"run.py")
    subprocess.run([sys.executable,str(q/"run.py")],check=True)
    for name in expected:
        check(q/name)
print("PASS: original source and four regenerated outputs match archived SHA-256")
