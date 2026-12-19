"""Post-design diagnostic of first Fourier quadrature area and sign sensitivity."""
import math,json
from pathlib import Path
from run import load
S=math.sin(math.tau/5)
def area(key,R):
    v,eps,dt,i=key
    A0=R[0][11];w0=sum(R[0][7:9])
    points=[]
    for r in R:
        t=r[5];A=r[11];w=sum(r[7:9]);b=sum(r[9:11])
        leak=max(0.,1-b/w)
        approx=2*A0*S/w
        main=2*A*S/w
        bound=abs(approx-main)+leak
        assert abs(main)<=b/w+1e-12
        points.append(dict(t=t,area_ratio=A/A0,gain=w/w0,projected_sign=main,linear_prediction=approx,
                           leakage=leak,absolute_deviation_bound=bound,certified_negative=main+leak<0))
    return dict(v=v,eps=eps,dt=dt,i=i,k=R[0][1],points=points)
def summarize(A):
    keys=[]
    for g in A:
        k=g['v'],g['eps'],g['dt']
        if k not in keys:keys.append(k)
    groups=[]
    for k in keys:
        trials=[g for g in A if (g['v'],g['eps'],g['dt'])==k]
        for t in (60,120):
            rows=[g['points'][t//5] for g in trials]
            rec=dict(v=k[0],eps=k[1],dt=k[2],N=len(trials),t=t,max_area_relative=max(abs(1-r['area_ratio']) for r in rows),
                     sign_lower=min(abs(r['projected_sign'])-r['leakage'] for r in rows),
                     max_abs_bound=max(r['absolute_deviation_bound'] for r in rows),
                     negative=sum(r['certified_negative'] for r in rows))
            groups.append(rec)
    return groups
if __name__=='__main__':
    D=load('samples.txt')
    A=[area(k,r) for k,r in D.items()]
    g=summarize(A)
    for row in g:print(row)
    Path('area.json').write_text(json.dumps(dict(summary=g,trials=A),indent=1)+'\n')
