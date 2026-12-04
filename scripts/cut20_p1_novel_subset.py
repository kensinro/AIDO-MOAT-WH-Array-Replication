#!/usr/bin/env python3
"""CUT20-C: reproduce the frozen Protocol 1 NOVEL subset directly from archives.
This diagnostic checks only case matching and endpoint denominators; it does not
claim new-topology discovery or independence of synthetic generator design.
"""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data" / "p1"

def load(name):
    return json.loads((D / name).read_text(encoding="utf-8"))

def summarize():
    truth = load("truth_n100.json")["cases"]
    predictions = load("predictions_n100.json")["cases"]
    frozen = load("original_score_results.json")["stress_block_results"]["NOVEL"]
    tr = {x["case_id"]: x for x in truth}
    pr = {x["case_id"]: x for x in predictions}
    assert len(tr) == len(truth) == len(pr) == len(predictions) == 100
    assert set(tr) == set(pr)
    cases = []
    for cid, t in tr.items():
        if t["stress_block"] != "NOVEL":
            continue
        p = pr[cid]
        truth_fault = bool(t["fault"])
        predicted_fault = bool(p["fault_detected"])
        cases.append({
            "case_id": cid,
            "truth_topology": t["topology"],
            "predicted_topology": p["topology"],
            "topology_exact": t["topology"] == p["topology"],
            "detection_correct": truth_fault == predicted_fault,
            "action_correct": t["correct_action"] == p["action"],
            "exact_fault_set": set(t["fault_set"]) == set(p["diagnosed_fault_set"]),
        })
    cases.sort(key=lambda x: x["case_id"])
    assert len(cases) == 20
    totals = {
        "n": len(cases),
        "detection_correct": sum(x["detection_correct"] for x in cases),
        "action_correct": sum(x["action_correct"] for x in cases),
        "topology_exact": sum(x["topology_exact"] for x in cases),
        "truth_topology_counts": dict(sorted(Counter(x["truth_topology"] for x in cases).items())),
        "predicted_topology_counts": dict(sorted(Counter(x["predicted_topology"] for x in cases).items())),
    }
    # Original localization endpoint is restricted to the report's explicit
    # diagnostic eligibility semantics. Preserve its 12/20 frozen result.
    assert totals["detection_correct"] == frozen["det_correct"] == 17
    assert totals["action_correct"] == frozen["action_correct"] == 17
    assert totals["topology_exact"] == frozen["topo_correct"] == 0
    return {"protocol": "P1 frozen pre-P2", "subset": "NOVEL",
            "is_independent_cohort": False, "totals": totals,
            "archived_eligible_localization_correct": frozen["loc_correct"],
            "archived_eligible_localization_denominator": frozen["diag_n"],
            "cases": cases,
            "claim_boundary": "Synthetic prespecified overlapping subset; zero exact unseen-topology classification (0/20). Protocol 2 designed conformance does not reverse this historical failure and is not novel discovery."}

if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2, ensure_ascii=False))
