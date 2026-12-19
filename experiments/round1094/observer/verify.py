from generate import *
from decode import infer
import csv
rows=list(csv.DictReader(open('controls.csv')))
assert len(rows)==1152
for row in rows:
 s=laws.index(row['law']);g=graph(s,int(row['id']))
 assert g.shape==(125,4) and np.all(np.diff(np.sort(g),axis=1)>0)
 A=np.zeros((125,125));A[np.arange(125)[:,None],g]=1
 assert np.all(A==A.T) and np.trace(A)==0
prim=list(csv.DictReader(open('scores.csv')))
for k in ['nrmse','velerr','maxvelerr']:
 z=np.array([float(r[k]) for r in prim]);print(k,z.min(),np.median(z),z.mean(),z.max())
print('Primary count',len(prim),'passes',sum(int(r['pass']) for r in prim))
for f in d['families']:
 for scale in ['1','4']:
    a=[r for r in rows if r['family']==f and r['step']==scale and r['noise']=='1e-07' and int(r['channels'])==125 and int(r['train'])==256]
    print(f,scale,len(a),*[np.round(np.mean([float(r[k]) for r in a]),6) for k in ['order','speed','graph','classok','pass']])
