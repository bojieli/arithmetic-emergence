# weak-binding exponent: bind = 1-E/(mJ) ~ J^p, predicted p = 2/(4-d). Uses branch.txt rows with R=400, rms in [25,60] (box-independent, weak)
import math,collections
rows=collections.defaultdict(list)
for l in open('branch.txt'):
    if not l.startswith('d='):continue
    q={k:float(v) for k,v in (t.split('=') for t in l.split())}
    if q['R']==400 and 25<=q['rms']<=60 and q['bind']>0 and q['umax']<0.12:rows[q['d']].append(q)
for d in sorted(rows):
    v=sorted(rows[d],key=lambda q:q['J'])
    if len(v)<3:continue
    xs=[math.log(q['J']) for q in v];ys=[math.log(q['bind']) for q in v];n=len(v)
    mx=sum(xs)/n;my=sum(ys)/n;p=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)
    xr=[math.log(q['rms']) for q in v];mr=sum(xr)/n;pr=sum((x-mx)*(y-mr) for x,y in zip(xs,xr))/sum((x-mx)**2 for x in xs)
    print('d=%g n=%d J %.4g..%.4g bind %.3e..%.3e  fitted p=%.3f predicted %.3f ; rms~J^%.3f predicted %.3f'%(d,n,v[0]['J'],v[-1]['J'],v[0]['bind'],v[-1]['bind'],p,2/(4-d) if d<4 else float('nan'),pr,-1/(4-d) if d<4 else float('nan')))
