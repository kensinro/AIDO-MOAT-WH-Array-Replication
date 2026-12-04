"""Replay archived normalized features in a Linux chroot; run as root in a disposable environment.
This is retrospective decision-stage reproduction, not raw regeneration or fresh Gold scoring."""
import base64, collections, hashlib, io, json, os, pathlib, subprocess, sys, tempfile, zipfile
HERE=pathlib.Path(__file__).resolve().parent
def digest(b): return hashlib.sha256(b).hexdigest()
def main():
    if sys.platform != "linux" or os.geteuid()!=0:
        raise SystemExit("Requires Linux and chroot privilege; use a disposable Linux environment.")
    archive=HERE/"ARRAY_CUT15_opaque_replay.zip.b64"
    raw=base64.b64decode(archive.read_text().strip(),validate=True)
    if digest(raw)!="26ef292b55f1d1fffce6d5381e65c5f4e8a15efa7f4619d135e620a1314bc5eb": raise ValueError("Archive hash mismatch")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        if set(z.namelist())!={"adapter.py","opaque.json","replay.py","evaluation.json","evaluator_mapping.json","predictions_frozen.json","summary.json"} or z.testzip() is not None: raise ValueError("Archive inventory/CRC mismatch")
        summary=json.loads(z.read("summary.json"))
        for name,key in [("adapter.py","source_sha256"),("opaque.json","input_sha256"),("predictions_frozen.json","prediction_sha256")]:
            if digest(z.read(name))!=summary[key]: raise ValueError(name)
        with tempfile.TemporaryDirectory() as t:
            root=pathlib.Path(t);stage=root/"stage";stage.mkdir(mode=0o755)
            script=root/"replay.py";script.write_bytes(z.read("replay.py"))
            for n in ("adapter.py","opaque.json"): (stage/n).write_bytes(z.read(n))
            result=subprocess.check_output([sys.executable,str(script),"--worker",str(stage),str(archive.resolve())],cwd=stage,env={"PATH":"/usr/bin:/bin"},close_fds=True)
        if result!=z.read("predictions_frozen.json"): raise ValueError("Prediction bytes mismatch")
        out=json.loads(result)
        if out["uid"]!=65534 or not out["host_archive_inaccessible"] or len(out["predictions"])!=90: raise ValueError("Worker condition mismatch")
        # Historical evaluation flags are recounted, not rescored against original Gold.
        rows=json.loads(z.read("evaluation.json"))
        mapping=json.loads(z.read("evaluator_mapping.json"))
        if len(rows)!=90 or len(mapping)!=90 or len({r["case_id"] for r in rows})!=90: raise ValueError("Evaluation inventory")
        by_id={r["case_id"]:r for r in rows}
        if any(by_id[mapping[r["opaque_id"]]]["state"]!=r["state"] for r in out["predictions"]): raise ValueError("State mapping mismatch")
        counts={k:sum(r[k] for r in rows) for k in summary["matches"]}
        states=dict(collections.Counter(r["state"] for r in out["predictions"]))
        if counts!=summary["matches"] or states!=summary["states"]: raise ValueError("Recount mismatch")
    print(json.dumps({"prediction_sha256":digest(result),"uid":out["uid"],"historical_evaluation_flag_recount":counts,"states":states},indent=2))
    print("PASS: byte-identical historical decision replay; not raw telemetry regeneration or fresh Gold scoring.")
if __name__=="__main__": main()
