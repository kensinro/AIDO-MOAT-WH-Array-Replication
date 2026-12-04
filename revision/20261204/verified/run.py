"""Run the byte-preserved CUT03/CUT19 packet in a temporary directory."""
import base64, hashlib, io, os, pathlib, subprocess, sys, tempfile, zipfile

def main():
    archive = base64.b64decode(pathlib.Path(__file__).with_name("CUT19.zip.b64").read_text().strip(), validate=True)
    expected = "08d5adf36ba8ed582f488aa8e00641caa3fe5b3abf209de1aeeaca62a02f7e8c"
    if hashlib.sha256(archive).hexdigest() != expected:
        raise SystemExit("Archive SHA-256 mismatch")
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        with zipfile.ZipFile(io.BytesIO(archive)) as z:
            for name in z.namelist():
                if not (root/name).resolve().is_relative_to(root.resolve()):
                    raise ValueError("Unsafe archive path")
            z.extractall(root)
        for line in (root/"SHA256SUMS").read_text().splitlines():
            digest, name = line.split(maxsplit=1)
            if hashlib.sha256((root/name).read_bytes()).hexdigest() != digest:
                raise SystemExit("Member hash mismatch: "+name)
        print("Archive SHA-256 and member manifest verified", flush=True)
        frozen = (root/"case_results.csv").read_bytes()
        env = dict(os.environ, PYTHONPATH=str(root/"ref"))
        subprocess.run([sys.executable,"-m","unittest","-v","test_probe_receipt","test_sequential_receipt","test_historical_regression"],cwd=root/"adapter",env=env,check=True)
        if (root/"case_results.csv").read_bytes()!=frozen:
            raise SystemExit("Case-level results changed")
        print("Case-level results byte-identical")
if __name__ == "__main__":
    main()
