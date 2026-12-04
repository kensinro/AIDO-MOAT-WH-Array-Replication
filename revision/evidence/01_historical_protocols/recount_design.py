"""Reconstruct historical case-design inventory from existing frozen scoring records.
Run from repository root: python revision/evidence/01_historical_protocols/recount_design.py
No numerical injection generation or prediction regeneration is performed.
"""
import csv, hashlib, json, argparse
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[3]
SPEC=[
("P1","data/p1/truth_n100.json","cases","stress_block",["topology","correct_action","fault","fault_set","repair_targets"],"899414b31d9914622b851bdc147d4cb86a08ceceba8e3aa53e6c44c9c43e8f51"),
("P2","data/p2/final_panel_n240.json","rows","block",["expected","observed","correct"],"86cbda6c1ab95269d3828bb47eb79a6e1c2065fbcba14ebc5b9929a7f788c639"),
("P3A","data/p3/comparator/gold_n32.json","cases","design_family",["truth_topology","truth_action","truth_fault","truth_fault_set","truth_resolution_entitlement","truth_repair_targets"],"9d58d074f9173d95bab21d3901d2b37c472a5b9251adee602a6b56fdb3ffc911")]
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,default=Path("design_recount"))
    out=parser.parse_args().out
    out.mkdir(parents=True,exist_ok=True)
    results={}; records=[]
    for panel,fn,key,family,fields,digest in SPEC:
        b=(ROOT/fn).read_bytes()
        h=hashlib.sha256(b).hexdigest()
        if h!=digest: raise ValueError("Source hash mismatch: "+fn)
        rows=json.loads(b)[key]
        ids=[r.get("case_id",r.get("id")) for r in rows]
        assert None not in ids and len(set(ids))==len(rows)
        results[panel]={"n":len(rows),"sha256":h,"families":dict(Counter(r[family] for r in rows)),"cross_tabs":{f:dict(Counter(json.dumps(r.get(f),sort_keys=True) for r in rows)) for f in fields},"limit":"Archived labels/outputs only; not original injection mechanism, seed or numerical parameter distribution."}
        for r,i in zip(rows,ids):
            records.append({"panel":panel,"case_id":i,"family":r[family],"fields":json.dumps({f:r.get(f) for f in fields},sort_keys=True)})
    assert [v["n"] for v in results.values()]==[100,240,32]
    (out/"design_summary.json").write_bytes(json.dumps(results,indent=2).encode())
    with (out/"case_design.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=records[0]);w.writeheader();w.writerows(records)
    for fn,digest in [("case_design.csv","3b2dcf4b4d6d43fef2f6b28eb7dbc3ebe7a070dcf714932045ebd36b4efdcccc"),("design_summary.json","9cc7b7f5905c56808cd0b26da7db8770bd97ba5be5d6281de5a2a2a401fd5362")]:
        if hashlib.sha256((out/fn).read_bytes()).hexdigest()!=digest: raise ValueError("Output mismatch: "+fn)
    print("PASS: 372 historical design records, three source hashes, two frozen output hashes")
if __name__=="__main__": main()
