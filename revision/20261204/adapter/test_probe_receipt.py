import unittest
from dataclasses import dataclass,replace
from probe_receipt import ProbeResult, acquire
@dataclass(frozen=True)
class Receipt:
    receipt_id:str; case_id:str; channel:str; kind:str
class Test(unittest.TestCase):
    def setUp(self):
        self.r=Receipt('r','c','verification_plan_exists','ADMITTED_OBSERVATION'); self.p=ProbeResult('p','c',0,('r',)); self.reg={'r':self.r}
    def test_positive(self): self.assertEqual(acquire('p','c',self.p,self.reg),(0,(('verification_plan_exists','r'),)))
    def test_no_receipts(self): self.assertEqual(acquire('p','c',replace(self.p,receipt_ids=()),self.reg),(0,()))
    def test_invalid(self):
        for p in [replace(self.p,probe_id='q'),replace(self.p,case_id='x'),replace(self.p,observed=True),replace(self.p,observed=float('nan')),replace(self.p,observed=float('inf')),replace(self.p,receipt_ids=('r','r')),replace(self.p,receipt_ids=('unknown',)),replace(self.p,receipt_ids=(0,))]:
            with self.subTest(p=p),self.assertRaises(ValueError): acquire('p','c',p,self.reg)
    def test_registry(self):
        for r in [replace(self.r,kind='MODEL_PREDICTION'),replace(self.r,case_id='x'),replace(self.r,receipt_id='q')]:
            with self.subTest(r=r),self.assertRaises(ValueError): acquire('p','c',self.p,{'r':r})
if __name__=='__main__': unittest.main()
