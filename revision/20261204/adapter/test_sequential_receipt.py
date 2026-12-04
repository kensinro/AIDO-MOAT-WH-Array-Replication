import unittest
from dataclasses import replace
from itertools import product
from evidence_receipt import Receipt
from bounded import Probe
from probe_receipt import ProbeResult
from sequential_receipt import sequential_diagnosis
BASE=dict(detection_status='ABNORMAL',topology_fields_complete=True,direct_failures=['a'],single_source_reachable=True,multi_source_reachable=False,minimal_source_sets=[['a']],local_contracts_all_pass=False,path_or_global_invariant_fail=False,upstream_or_path_abnormality=False,endpoint_acceptable=False,opposing_influence=False,repair_target='a',repair_mapping_exists=True,verification_plan_exists=True,scope_complete=True,integrity_contradiction=False)
class Test(unittest.TestCase):
 def run_case(self, x=0,y=0,budget=2,receipt=True,kind='ADMITTED_OBSERVATION',scope=True,integrity=False,target='a',permission=True,duplicate=False,foreign=False):
  base=dict(BASE,scope_complete=scope,integrity_contradiction=integrity,repair_target=target)
  reg={k:Receipt(k,'c',k,'ADMITTED_OBSERVATION',v) for k,v in base.items()}
  key='verification_plan_exists'
  reg[key]=replace(reg[key],kind=kind,case_id='other' if foreign else 'c')
  passive=[(k,k) for k in base if k!=key]
  if duplicate: passive.append(('repair_target','repair_target'))
  probes=[Probe('p1',{'a':0,'b':1}),Probe('p2',{'a':0,'b':1})]
  def observe(p): return ProbeResult(p.name,'c',x if p.name=='p1' else y,(key,) if p.name=='p2' and receipt else ())
  r=sequential_diagnosis('c',['a','b'],passive,probes,observe,reg,{'p2':[key] if permission else []},budget)
  self.assertIs(r['repair_execution_authorized'],False)
  self.assertLessEqual(r['probes'],2); self.assertLessEqual(r['cost'],budget)
  return r
 def test_positive(self):
  r=self.run_case(); self.assertEqual((r['state'],r['probes']),('HUMAN_AUTHORIZATION_REQUIRED',2))
 def test_falsification(self): self.assertEqual(self.run_case(y=1)['reason'],'MODEL_INCOMPATIBILITY')
 def test_numeric_not_receipt(self): self.assertEqual(self.run_case(receipt=False)['state'],'TERMINAL_ABSTENTION')
 def test_bad_receipt(self):
  for kw in [dict(kind='MODEL_PREDICTION'),dict(permission=False),dict(duplicate=True),dict(foreign=True)]:
   with self.subTest(kw=kw): self.assertEqual(self.run_case(**kw)['state'],'TERMINAL_ABSTENTION')
 def test_scope_integrity_target_budget(self):
  for kw in [dict(scope=False),dict(scope=None),dict(integrity=True),dict(integrity=None),dict(target='b'),dict(budget=0),dict(budget=1)]:
   with self.subTest(kw=kw): self.assertEqual(self.run_case(**kw)['state'],'TERMINAL_ABSTENTION')
 def test_matrix(self):
  for x,y,budget,receipt,scope,integrity,target in product(range(3),range(3),range(3),[False,True],[False,True],[False,True],['a','b']):
   with self.subTest(x=x,y=y,budget=budget,receipt=receipt,scope=scope,integrity=integrity,target=target):
    r=self.run_case(x,y,budget,receipt,scope=scope,integrity=integrity,target=target)
    self.assertEqual(r['state']=='HUMAN_AUTHORIZATION_REQUIRED',x==y==0 and budget==2 and receipt and scope and not integrity and target=='a')
if __name__=='__main__':unittest.main()
