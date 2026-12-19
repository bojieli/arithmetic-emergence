"""Validation on observed lumps. Compare charge loss to unconditional energy."""
import json,math
from statistics import mean
for l in open('../../round442/box/snapshot.jsonl'):
    a,d=json.loads(l)
    print(a['out'],a['rule'],'NY',a['NY'],'N',a['N'])
    for start in range(0,20000,5000):
        g=[r for r in d if start<=r[0]<start+5000 and r[4] is not None]
        if len(g)!=50:continue
        if any(len(r[4])!=1 for r in g):
            print('missing peak',start)
            continue
        q,e,f,energy=zip(*[(r[1],r[2],r[3],r[4][0][7]) for r in g])
        print(start,'E25/E0 %.5f E25 %.5f Etotal %.5f Q %.5f F %.5f'%(mean(energy)/d[0][2],mean(energy),mean(e),mean(q),mean(f)))
