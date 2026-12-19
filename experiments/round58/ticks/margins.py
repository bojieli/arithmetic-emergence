"""Retrospective deterministic sensitivity to additive error in the rotated global observation."""
from run import *
out=[]
for axis in range(3):
    path=Path(f'axis{axis}_extended1.txt')
    if not path.exists():continue
    data,pre=read(path)
    for k in range(4):
        y=projections(data[k,0],pre,False)
        for label,z,phase in [('known',y['global'],0),('blind',y['blind'],0),('midpoint',y['blind'],math.pi/8)]:
            for window in (1,26):
                rows=[]
                for i in (0,1):
                    r=[(q[i]*cmath.exp(-1j*phase)) for q in z]
                    for t in range(601):
                        part=r[max(0,t-window+1):t+1]
                        x=sum(part).real/sum(map(abs,part))
                        rows.append((x,t,i))
                margin,t,i=min(rows)
                out.append(dict(axis=axis,case=k,reader=label,window=window,worst=margin,tick=t,sign=(1,-1)[i],
                    phase_bound_degrees=math.degrees(2*math.asin(margin/2)) if margin>0 else None))
Path('margins.json').write_text(json.dumps(out,indent=1)+'\n')
for label in ('known','blind','midpoint'):
    for w in (1,26):
        a=min((r for r in out if r['reader']==label and r['window']==w),key=lambda q:q['worst'])
        print(label,w,a)
