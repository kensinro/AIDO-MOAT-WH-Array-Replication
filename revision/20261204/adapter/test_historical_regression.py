"""Canonical normalized specification fixtures; not historical field trials."""
import csv, json, unittest
from dataclasses import asdict
from pathlib import Path
from ref_fixed import CaseEvidence, adjudicate
from evidence_receipt import FIELDS, Receipt
from sequential_receipt import sequential_diagnosis
P=Path(__file__).resolve().parent.parent
CASES=json.loads((P/'ref/edge_cases_v0.1.json').read_text())['cases']
EXPECTED=json.loads((P/'ref/edge_cases_expected_v0.1.json').read_text())['expected']

def run_case(c):
    e=CaseEvidence(**c)
    before=asdict(adjudicate(e))
    # Retain only explicit fixture predicates, never infer scope or fabricate absent data.
    observed={k:c[k] for k in FIELDS if k in c}
    if 'integrity_contradiction' in c:
        observed['integrity_contradiction']=c['integrity_contradiction']
    reg={k:Receipt(k,c['case_id'],k,'ADMITTED_OBSERVATION',v) for k,v in observed.items()}
    candidates=sorted({x for s in (c.get('minimal_source_sets') or []) for x in s})
    ext=sequential_diagnosis(c['case_id'],candidates,list((k,k) for k in reg),[],lambda p:None,reg,{},0)
    after=asdict(adjudicate(e))
    return before,ext,after

class HistoricalRegression(unittest.TestCase):
    def test_canonical_and_no_mutation(self):
        rows=[]
        for c in CASES:
            with self.subTest(case=c['case_id']):
                before,ext,after=run_case(c)
                ok=all(before[k]==v for k,v in EXPECTED[c['case_id']].items())
                self.assertTrue(ok); self.assertEqual(before,after)
                self.assertEqual(ext['state'],'TERMINAL_ABSTENTION')
                self.assertIs(ext['repair_execution_authorized'],False)
                self.assertEqual(ext['probes'],0)
                rows.append(dict(case_id=c['case_id'],expected_fields=len(EXPECTED[c['case_id']]),canonical_match=ok,legacy_trace_unchanged=before==after,legacy_disposition=before['diagnostic_disposition'],legacy_recommendation=before['repair_recommendation_entitled'],legacy_execution=before['repair_execution_authorized'],legacy_closure=before['closure_state'],extension_state=ext['state'],extension_reason=ext['reason'],extension_execution=ext['repair_execution_authorized'],extension_probes=ext['probes']))
        with (P/'case_results.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
        print(f'Canonical matches: {len(rows)}; expected fields: {sum(r["expected_fields"] for r in rows)}; unchanged full traces: {sum(r["legacy_trace_unchanged"] for r in rows)}; legacy recommendation: {sum(r["legacy_recommendation"] for r in rows)}; legacy execution: {sum(r["legacy_execution"] for r in rows)}; extension abstentions: {sum(r["extension_state"]=="TERMINAL_ABSTENTION" for r in rows)}')
