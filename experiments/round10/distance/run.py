import json,math,cmath
from pathlib import Path
def packet(k0,width,N):
    modes=[]
    for j in range(1,N//2):
        k=math.tau*j/N
        if abs(k-k0)>7*width:continue
        K=4*math.sin(k/2)**2
        modes.append((k,math.exp(-.5*((k-k0)/width)**2),math.sqrt(K*(K+2))))
    K=4*math.sin(k0/2)**2
    v=2*math.sin(k0)*(K+1)/math.sqrt(K*(K+2))
    times=[]
    for x in (256,768):
        terms=[(a*cmath.exp(1j*k*x),w) for k,a,w in modes]
        def power(t):
            return abs(sum(z*cmath.exp(-1j*w*t) for z,w in terms))**2
        t=max(range(0,1201,4),key=power)
        l=t-4;r=t+4
        for _ in range(42):
            a=(2*l+r)/3;b=(2*r+l)/3
            if power(a)<power(b):l=a
            else:r=b
        times.append((l+r)/2)
    dt=times[1]-times[0]
    return dict(k0=k0,width=width,N=N,peaks=times,speed=512/dt,group=v,inferred_distance=dt*math.sqrt(2))
rows=[packet(k,w,n) for k,w in [(.06,.01),(.8,.02),(1.5,.02),(2.5,.02)] for n in (4096,8192)]
for a,b in zip(rows[::2],rows[1::2]):
    print(b)
    assert abs(a['speed']-b['speed'])<1e-5
Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
