"""Additive bridge: numeric observations never serve as predicate receipts.
Trusted pre-admitted registry and probe/channel permissions are stipulated fixtures.
Scope receipt is a prerequisite, not an independently computed certificate.
"""
from copy import deepcopy
from probe_receipt import acquire
from evidence_receipt import normalizer
from native_bridge import native_diagnosis

EXTRA = {'scope_complete', 'integrity_contradiction'}

def sequential_diagnosis(case_id, candidates, passive, probes, observe, registry,
                         permitted_channels, budget, adaptive=False):
    registry = deepcopy(registry)
    permissions = {k:frozenset(v) for k,v in permitted_channels.items()}
    receipts = list(passive)
    attempted = []
    def validate_receipts(items):
        channels, ids = set(), set()
        for ch, rid in items:
            r = registry.get(rid)
            if r is None or (r.receipt_id,r.case_id,r.channel,r.kind)!=(rid,case_id,ch,'ADMITTED_OBSERVATION'):
                raise ValueError('invalid receipt identity')
            if ch in channels or rid in ids:
                raise ValueError('duplicate or contradictory receipt')
            channels.add(ch); ids.add(rid)
    def read(p):
        attempted.append((p.name,p.cost))
        value, added = acquire(p.name,case_id,observe(p),registry)
        if any(ch not in permissions.get(p.name,()) for ch,_ in added):
            raise ValueError('probe/channel mismatch')
        validate_receipts(receipts+list(added))
        receipts.extend(added)
        return value
    def normalize(_numeric_trace):
        validate_receipts(receipts)
        extras={ch:registry[rid].value for ch,rid in receipts if ch in EXTRA}
        if extras.get('scope_complete') is not True or extras.get('integrity_contradiction') is not False:
            raise ValueError('scope or integrity prerequisite not established')
        n=normalizer(case_id,registry)([(ch,rid) for ch,rid in receipts if ch not in EXTRA])
        n['integrity_contradiction']=False
        return n
    try:
        validate_receipts(receipts)
        r=native_diagnosis(candidates,(),probes,read,normalize,budget,adaptive)
    except (ValueError,KeyError,TypeError,RuntimeError,AttributeError,OverflowError) as exc:
        r={'state':'TERMINAL_ABSTENTION','reason':'INVALID_EVIDENCE_OR_INPUT',
           'probes':len(attempted),'cost':sum(c for _,c in attempted),
           'repair_execution_authorized':False,'error':type(exc).__name__}
    r['receipt_trace']=list(receipts)
    r['attempted_probes']=[p for p,_ in attempted]
    return r
