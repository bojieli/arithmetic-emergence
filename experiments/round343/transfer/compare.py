from theory import *
from pathlib import Path
rows=json.load(open('plan.json'))[0]
gpu={}
if Path('raw0.txt').exists():
    for line in open('raw0.txt'):
        v=line.split()
        if v[0]=='0':gpu[int(v[1]),int(v[2])]=list(map(float,v[3:]))
tests=[]
for line in open('audit.txt'):
    v=line.split();row,P=map(int,v[:2]);x,y,z,w,E,W=map(float,v[2:])
    if not P:continue
    d=dict(row=row,P=P,Q=E,work=W,cross_error=abs(W/E-1),theory_error=abs(energy(pred(rows,rows['rows'][row],P))/E-1))
    if gpu:
        obs=gpu[row,P]
        d.update(gpu_error=abs(obs[1]/E-1),complex_error=math.hypot(*[a-b for a,b in zip(obs[7:11],(x,y,z,w))])/math.hypot(x,y,z,w))
    tests.append(d)
if gpu:json.dump(tests,open('comparison.json','w'),indent=2)
for k in tests[0].keys():
    if 'error' in k:print(k,max(d[k] for d in tests))
