"""Verify and replay the archived R1.2 controlled synthetic packet."""
import base64, hashlib, io, json, pathlib, subprocess, sys, tempfile, zipfile
HERE = pathlib.Path(__file__).resolve().parent
def main():
    raw = base64.b64decode((HERE / "ARRAY_R12_StageB_Traceable_20261202.zip.b64").read_text().strip(), validate=True)
    assert hashlib.sha256(raw).hexdigest() == "a03fca01c53faae93960ef214f0e041853d832b66c8f47dfc9543f048fbb8ac8"
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            assert set(z.namelist()) == {"README.md","run.py","ref_fixed.py","blind_fixed.py","results.json","metrics.json","MANIFEST_SHA256.json"}
            assert z.testzip() is None
            z.extractall(root)
        manifest = json.loads((root / "MANIFEST_SHA256.json").read_text())
        for name, digest in manifest["files"].items():
            assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest, name
        frozen = {n:(root/n).read_bytes() for n in ("results.json","metrics.json")}
        subprocess.run([sys.executable, "run.py"], cwd=root, check=True)
        for n, data in frozen.items():
            assert (root/n).read_bytes() == data, n
    print("PASS: archive identity, member hashes, and byte-identical scope results. Controlled synthetic fixtures only.")
if __name__ == "__main__":
    main()
