#!/usr/bin/env python3
"""Deletion pass (2026-12-25, reviewer suggestion): from the annealed
tuples for all K in 235..400, every k-subset obtained by deleting the
largest elements of a K-tuple (K>=k) is still admissible (a subset of an
admissible set misses the same residue classes).  For each k keep the
minimum sum over all such deletions and the original tuple.  This
lowered 156 of the 166 bounds.  Applied on 2026-12-25 to the annealed bounds.json of the previous
commit (lowering 156 of 166 bounds, total 415,222); rerunning on the
current bounds.json is idempotent and lowers 0 further bounds."""
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
data=json.load(open(os.path.join(HERE,"bounds.json")))
out=[]; lowered=0
for row in data:
    k=row["k"]; best=(row["sum"],row.get("deletion_source_k",k),row["tuple"])
    for src in data:
        if src["k"]>=k:
            t=sorted(src["tuple"])[:k]; s=sum(t)
            if s<best[0]: best=(s,src["k"],t)
    if best[0]<row["sum"]: lowered+=1
    r=dict(row); r["sum"]=best[0]; r["tuple"]=best[2]
    r["diameter"]=max(best[2]); r["deletion_source_k"]=best[1]
    out.append(r)
json.dump(out,open(os.path.join(HERE,"bounds.json"),"w"))
print(f"deletion pass: lowered {lowered} of {len(out)} bounds")
