from pathlib import Path
import math,json
z=json.loads(Path('results.json').read_text());l={}
for x in z:
    i,j,k=x['i'],x['j'],x['k']
    o=x['obs'][k];l[i,j,k]=x
    for a,b,c in zip(o,x['pred'],x['delta']):
        d=a-b if k==4 else math.remainder(a-b,2*math.pi)
        assert abs(d-c)<1e-13
    if k==3 and j in [3,9]:print('phase',i,j,x['pred'][-1],o[-1],x['delta'][-1])
for k in range(5):
    flip=max(abs(l[i,j,k]['delta'][-1]-l[i,h,k]['delta'][-1]) for i in (0,2) for j,h in [(3,10),(7,11)])
    print(k,'flip difference',flip)
print('passes',sum(x['passed'] for x in z))
