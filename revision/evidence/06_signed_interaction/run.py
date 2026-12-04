import itertools as it,json,hashlib,csv
from pathlib import Path
P=Path(__file__).parent
H=list(it.product((0,1),repeat=3))
# A,B merge at C; observed branch sensors and merge residual. Explicit signed interactions.
def simulate(h):
 a,b,c=h
 return (a,b,a-b+c+2*a*b-2*b*c)
def predict(h,model):
 a,b,c=h
 if model=='unsigned':return (a,b,a+b+c)
 if model=='signed_additive':return (a,b,a-b+c)
 return (a,b,a-b+c+2*a*b-2*b*c)
# Separate lookup generator from forward comparator implementation (same declared equations).
GOLD={(0,0,0):(0,0,0),(0,0,1):(0,0,1),(0,1,0):(0,1,-1),(0,1,1):(0,1,-2),(1,0,0):(1,0,1),(1,0,1):(1,0,2),(1,1,0):(1,1,2),(1,1,1):(1,1,1)}
assert all(simulate(h)==v for h,v in GOLD.items())
rows=[]
for h,y in GOLD.items():
 for mask in it.product((0,1),repeat=3):
  if not any(mask):continue
  obs=[v if m else None for v,m in zip(y,mask)]
  for model in ('unsigned','signed_additive','interaction'):
   compatible=[k for k in H if all(not m or x==v for x,v,m in zip(predict(k,model),y,mask))]
   rows.append(dict(truth=h,obs=obs,mask=mask,model=model,compatible=compatible,inclusion=h in compatible,unique_correct=len(compatible)==1 and compatible[0]==h,unique_wrong=len(compatible)==1 and compatible[0]!=h,no_solution=not compatible))
summary={}
for model in ('unsigned','signed_additive','interaction'):
 summary[model]={}
 for name,cond in [('all',lambda r:True),('full',lambda r:all(r['mask'])),('merge_only',lambda r:r['mask']==(0,0,1)),('partial',lambda r:not all(r['mask']))]:
  rr=[r for r in rows if r['model']==model and cond(r)]
  summary[model][name]={'n':len(rr),**{k:sum(r[k] for r in rr) for k in ('inclusion','unique_correct','unique_wrong','no_solution')}}
(P/'inputs.json').write_text(json.dumps([{'fault':h,'residual':v} for h,v in GOLD.items()],indent=2))
(P/'results.json').write_text(json.dumps(rows,indent=2));(P/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
# Sensitivity to coefficient misspecification, with no recalibration of comparator.
shift=[]
for alpha,beta in [(0,0),(1,-1),(2,-2),(3,-3),(-2,2)]:
 for h in H:
  a,b,c=h;y=(a,b,a-b+c+alpha*a*b+beta*b*c)
  for model in ('unsigned','signed_additive','interaction'):
   k=[v for v in H if predict(v,model)==y]
   shift.append(dict(alpha=alpha,beta=beta,truth=h,model=model,residual=y,candidates=k,unique_correct=k==[h],unique_wrong=len(k)==1 and k[0]!=h,no_solution=not k))
(P/'sensitivity.json').write_text(json.dumps(shift,indent=2))
for alpha,beta in [(0,0),(1,-1),(2,-2),(3,-3),(-2,2)]:
 print(alpha,beta,[(m,sum(r['unique_correct'] for r in shift if r['alpha']==alpha and r['model']==m),sum(r['unique_wrong'] for r in shift if r['alpha']==alpha and r['model']==m)) for m in ('unsigned','signed_additive','interaction')])
