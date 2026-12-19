"""Plane-wave propagation in a cubic nearest-neighbour scalar recurrence. Standard library only."""
from math import sqrt, sin, cos, asin, fsum, log2
from pathlib import Path
import json

directions={'axis':(1,0,0),'face':(1,1,0),'body':(1,1,1),'oblique':(1,2,3)}
def unit(d):
    return [x/sqrt(sum(y*y for y in d)) for x in d]
def measure(h,m,c,k,d):
    # Launch a real cosine with its frame at -dt set equal to that at 0.
    # Translation invariance lets us evolve one amplitude exactly on the infinite grid.
    dt=.4*h
    p=[k*x for x in unit(d)]
    coeff=dt*dt*m*m
    u,old=1.,1.
    samples=[u]
    for _ in range(round(12/dt)):
        lap=fsum((u*cos(v*h)+u*cos(-v*h)-2*u) for v in p)
        u,old=2*u-old+(.4*c)**2*lap-coeff*u,u
        samples.append(u)
    # Least-squares oscillator coefficient on all time samples
    stiff=fsum(b*(2*b-a-z) for a,b,z in zip(samples,samples[1:],samples[2:]))/fsum(b*b for b in samples[1:-1])
    measured=2*asin(sqrt(stiff)*.5)/dt
    symbol=m*m+c*c*sum((2*sin(v*h/2)/h)**2 for v in p)
    exact=2*asin(dt*sqrt(symbol)/2)/dt
    assert abs(measured-exact)<2e-10
    return measured,abs(measured-exact)

data=[]
for power in range(1,7):
    h=2.**-power
    for model in ['shared','split']:
        readings=[]
        for m in (0,1,2):
            c=0.92 if model=='split' and m==2 else 1.
            assert (.4*h)**2*(m*m+12*c*c/h**2)<4
            rest,er=measure(h,m,c,0,directions['axis'])
            for k in (1,2):
                for direction,d in directions.items():
                    w,e=measure(h,m,c,k,d)
                    readings.append(dict(m=m,k=k,direction=direction,w=w,rest=rest,
                        residual=max(er,e),speed=sqrt((w*w-rest*rest)/k**2)))
        cal=readings[0]['speed']
        held=readings[1:]
        worst=max(abs(r['speed']/cal-1) for r in held)
        axial=next(r['speed'] for r in held if r['m']==0 and r['k']==2 and r['direction']=='axis')
        body=next(r['speed'] for r in held if r['m']==0 and r['k']==2 and r['direction']=='body')
        row=dict(model=model,h=h,calibration=cal,worst=worst,anisotropy=abs(body-axial),readings=readings)
        data.append(row)
        print(model,h,cal,worst,row['anisotropy'])
order=log2(data[-4]['worst']/data[-2]['worst'])
assert abs(order-2)<.01 and abs(data[-1]['worst']-.08)<.0001
res=max(r['residual'] for row in data for r in row['readings'])
print('order',order,'max spectral discrepancy',res)
short=[]
for power in range(1,7):
    h=2.**-power
    k=2/h
    axis=measure(h,0,1,k,directions['axis'])[0]/k
    body=measure(h,0,1,k,directions['body'])[0]/k
    short.append(dict(h=h,k=k,axis=axis,body=body))
    print('kh=2',h,axis,body)
assert max(abs(r['body']-short[0]['body']) for r in short)<1e-12
assert short[-1]['body']-short[-1]['axis']>.09
Path(__file__).with_name('results.json').write_text(json.dumps(dict(short=short,data=data,order=order,residual=res),indent=2)+'\n')
