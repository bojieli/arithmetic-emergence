import csv,numpy as np
a,b=[list(csv.DictReader(open(k))) for k in ['grid.csv','C.csv']]
assert len(a)==308 and len(b)==154
def val(row,key):return float(row[key])
scores=[]
for c in b:
 group=[r for r in a if r['code']==c['code']]+[c]
 assert len(group)==3
 def largest(key):return max(abs(val(r,key)) for r in group)
 e=max(largest('end'),largest('mean'))
 p=largest('worst')
 if min(val(r,'lag') for r in group)>.02 and largest('offset')<.003:
    scores.append((e+.35*p,p,max(e,p),c['code'],[round(val(r,'end'),5) for r in group],[round(val(r,'mean'),5) for r in group],[round(val(r,'worst'),5) for r in group]))
print(len(scores))
for c in [.05,.075,.1,.15]:
 print(c,sum(r[2]<c for r in scores))
for j in [0,1,2]:
 for row in sorted(scores,key=lambda r:r[j])[:3]:print(j,*row)
