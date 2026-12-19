# Convergence analysis. Input: scores.csv (score408.py output over legacy + new dirs). Output: tables to stdout.
import csv,sys,math,itertools
import numpy as np
from collections import defaultdict
from scipy.optimize import least_squares
rows=[r for r in csv.DictReader(open(sys.argv[1]))]
est=sys.argv[2] if len(sys.argv)>2 else 'main'
s0w=int(sys.argv[3]) if len(sys.argv)>3 else 210
f=lambda r,k:float(r[k])
D=defaultdict(dict)   # (sp,amp,target,T) -> (N,L,dt) -> eps in pp
V=defaultdict(dict)
for r in rows:
    if int(r['s0'])!=s0w or not int(r['matched'] if False else 1):continue
    if abs(f(r,'v')-f(r,'target'))>1.5e-4:continue
    if not int(r['valid']):continue
    key=(int(r['species']),f(r,'amp'),f(r,'target'),int(r['T']))
    D[key][(int(r['N']),int(f(r,'L')),round(f(r,'dt'),5))]=100*f(r,est)
def show(key):
    d=D[key];print('\n== species %d amp %.1f v %.2f T %d   eps(%s) in percentage points'%(*key,est))
    for (N,L,dt),e in sorted(d.items(),key=lambda x:(x[0][1],x[0][0],-x[0][2])):
        print('  N%-4d L%-4d h=%.3f dt=%-6g eps=%+.4f'%(N,L,L/N,dt,e))
def richardson_dt(d,N,L):
    pts=[(dt,d[(N,L,dt)]) for dt in (0.25,0.125,0.0625) if (N,L,dt) in d]
    if len(pts)<3:return None
    (a,ea),(b,eb),(c,ec)=pts
    r=(ea-eb)/(eb-ec) if abs(eb-ec)>1e-9 else float('nan')
    q=math.log(r)/math.log(2) if r>0 else float('nan')
    e0=ec+(ec-eb)/3          # q=2 assumed
    e1=ec+(ec-eb)           # q=1 assumed
    return dict(q=q,e0_q2=e0,e0_q1=e1,e_fine=ec)
if __name__=='__main__':
    for key in sorted(D):show(key)
    print('\n#### dt Richardson at each (N,L)')
    for key in sorted(D):
        for (N,L) in sorted({(n,l) for (n,l,dt) in D[key]}):
            rr=richardson_dt(D[key],N,L)
            if rr:print(key,N,L,{k:round(v,4) for k,v in rr.items()})
