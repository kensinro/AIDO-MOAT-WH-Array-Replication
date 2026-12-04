"""One-command reproduction of bounded MR evidence; not a raw telemetry pipeline."""
import argparse, json, os, pathlib, subprocess, sys, tempfile
ROOT=pathlib.Path(__file__).resolve().parent
TASKS=[
("historical_design","revision/evidence/01_historical_protocols/recount_design.py"),
("scope_certification","revision/evidence/02_scope_certification/reproduce.py"),
("rca_scoring","revision/evidence/03_rca_comparators/recount.py"),
("archive_and_sequential_regression","revision/20261204/verify_rc1.py"),
("development_predicate_reconstruction","revision/20261204/raw_replay/run.py"),
("signed_interaction","revision/evidence/06_signed_interaction/verify.py"),
("r24_integration_repair","revision/evidence/07_r24_integration/reproduce.py"),
("shared_evidence_and_gate_aggregate","revision/evidence/08_shared_gate/reproduce.py"),
("historical_opaque_replay","revision/evidence/05_external_replay/reproduce.py")]
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--include-isolated",action="store_true",help="Opt in to Linux chroot replay in a disposable privileged environment")
    p.add_argument("--report",type=pathlib.Path,default=pathlib.Path("reproduction_report.json"))
    a=p.parse_args()
    report=[]
    with tempfile.TemporaryDirectory() as tmp:
        for name,path in TASKS:
            if name=="historical_opaque_replay" and not a.include_isolated:
                report.append(dict(task=name,status="SKIPPED",reason="Requires explicit --include-isolated and Linux chroot privilege"))
                continue
            if name=="historical_opaque_replay" and (sys.platform!="linux" or os.geteuid()!=0):
                report.append(dict(task=name,status="FAIL",reason="Requested isolated replay but required privilege unavailable"))
                continue
            cmd=[sys.executable,str(ROOT/path)]
            if name=="historical_design": cmd+=["--out",str(pathlib.Path(tmp)/"design")]
            try:
                run=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=600)
                report.append(dict(task=name,status="PASS" if run.returncode==0 else "FAIL",returncode=run.returncode,stdout=run.stdout,stderr=run.stderr))
            except (OSError,subprocess.TimeoutExpired) as exc:
                report.append(dict(task=name,status="FAIL",reason=str(exc)))
    for row in report: print(row["status"],row["task"],flush=True)
    a.report.write_text(json.dumps(dict(python=sys.version,tasks=report),indent=2),encoding="utf-8")
    print("Report:",a.report)
    return int(any(r["status"]=="FAIL" for r in report))
if __name__=="__main__": sys.exit(main())
