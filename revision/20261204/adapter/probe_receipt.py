"""Candidate separation of model observations from admitted predicate receipts."""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class ProbeResult:
    probe_id: str
    case_id: str
    observed: float
    receipt_ids: tuple = ()

def acquire(probe_id, case_id, response, registry):
    if not isinstance(response, ProbeResult) or (response.probe_id,response.case_id)!=(probe_id,case_id):
        raise ValueError('probe/case mismatch')
    if type(response.observed) not in (int,float) or not isfinite(response.observed):
        raise ValueError('invalid observed value')
    if type(response.receipt_ids) is not tuple or any(type(r) is not str for r in response.receipt_ids) or len(set(response.receipt_ids))!=len(response.receipt_ids):
        raise ValueError('invalid receipt references')
    evidence=[]
    for rid in response.receipt_ids:
        r=registry.get(rid)
        if r is None or (r.receipt_id,r.case_id,r.kind)!=(rid,case_id,'ADMITTED_OBSERVATION'):
            raise ValueError('unadmitted receipt')
        evidence.append((r.channel,rid))
    return response.observed,tuple(evidence)
