"""Reconstruct and verify archived development replay; no raw telemetry rerun."""
import base64, hashlib, json, pathlib, subprocess, sys, tempfile, zipfile
HERE = pathlib.Path(__file__).resolve().parent

def verify():
    parts = sorted(HERE.glob("CUT34.part*.b64"))
    if [p.name for p in parts] != [f"CUT34.part{i:02d}.b64" for i in range(10)]:
        raise ValueError("CUT34 part inventory mismatch")
    raw = base64.b64decode("".join(p.read_text() for p in parts), validate=True)
    cut28 = HERE / "CUT28.zip"
    for data, expected in [(raw,"c2524c95442dafe1eb630fb8dda9990c47a18049afe13aadc28212cdeb8ab163"),(cut28.read_bytes(),"94c3af4bc0e12e5a8bdd945746b5b32a23b56d3693240fa269e9c2633620cbe6")]:
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError("Archive hash mismatch")
    with tempfile.TemporaryDirectory() as tmp:
        p=pathlib.Path(tmp)
        (p/"CUT34.zip").write_bytes(raw)
        with zipfile.ZipFile(cut28) as z:
            if z.testzip() is not None or sorted(z.namelist()) != ["cases.csv","recount.py","summary.json"]:
                raise ValueError("CUT28 inventory or CRC mismatch")
            for n in z.namelist():
                (p/n).write_bytes(z.read(n))
        subprocess.run([sys.executable,str(p/"recount.py"),str(p/"CUT34.zip"),"--out",str(p/"out")],check=True)
        a=json.loads((p/"summary.json").read_text())
        b=json.loads((p/"out/summary.json").read_text())
        if a != b or (p/"cases.csv").read_bytes() != (p/"out/cases.csv").read_bytes():
            raise ValueError("Recount output mismatch")
        if b["witnesses"] != {"UNKNOWN":270}:
            raise ValueError("Unexpected formal witness state")
    print("PASS: archive hashes, 90-case recount, frozen CSV and summary, 270 UNKNOWN witnesses.")
    print("Not raw telemetry regeneration or Gold scoring.")

if __name__ == "__main__":
    verify()
