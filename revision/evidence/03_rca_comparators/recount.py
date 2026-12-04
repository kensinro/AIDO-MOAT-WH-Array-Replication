"""Recount author-derived scoring rows; not prediction regeneration."""
import csv, json, math
from pathlib import Path
rows=list(csv.DictReader(Path(__file__).with_name("derived_scores.csv").open()))
def summarize(rows):
    n=len(rows)
    wh=sum(int(r["wh"]) for r in rows)
    out={"n":n,"WH_hit":wh,"WH_mean_size":sum(int(r["size"]) for r in rows)/n}
    for m in ("baro","mmbaro"):
        ranks=[int(r[m+"_rank"]) for r in rows]
        hits=[int(0<k<=int(r["size"])) for k,r in zip(ranks,rows)]
        both=sum(h*int(r["wh"]) for h,r in zip(hits,rows))
        a,b=wh-both,sum(hits)-both
        p=min(1.,2*sum(math.comb(a+b,i) for i in range(min(a,b)+1))/2**(a+b))
        out[m]={"success":sum(int(r[m+"_success"]) for r in rows),"hit1":sum(0<k<=1 for k in ranks),"hit3":sum(0<k<=3 for k in ranks),"hit5":sum(0<k<=5 for k in ranks),"matched":sum(hits),"both":both,"WH_only":a,"RCA_only":b,"neither":n-both-a-b,"p_exact":p,"MRR":sum(1/k if k else 0 for k in ranks)/n}
    return out
s={"overall":summarize(rows),"by_fault":{f:summarize([r for r in rows if r["fault"]==f]) for f in sorted({r["fault"] for r in rows})},"both_executable":summarize([r for r in rows if r["mmbaro_success"]=="1"])}
assert len(rows)==90 and all(v["n"]==15 for v in s["by_fault"].values())
assert (s["overall"]["WH_hit"],s["overall"]["baro"]["matched"],s["overall"]["mmbaro"]["matched"])==(55,63,62)
print(json.dumps(s,indent=2))
