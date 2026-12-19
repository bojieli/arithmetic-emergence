import math,subprocess,tempfile,json
from math import sin,pi,sqrt
from pathlib import Path
root=Path(__file__).resolve().parent
def mesh(n,N):
    C=lambda j:4*n**4*sin(pi*j/(12*n*n))**2
    w=lambda D:sqrt(D+2.3-sqrt(2.3**2+4.8*D))
    def gap(K):return w(C(1)+K)+w(C(2)+K)-w(C(3))
    lo,hi=0,4
    for _ in range(64):
        k=(lo+hi)/2
        if gap(k)>0:hi=k
        else:lo=k
    h=2*sin(pi/N)/sqrt(hi)
    def v(j,K):
        d=C(j)+K;f=w(d)
        return .1/(d-f*f+2*sqrt(1.2)*f-.1)
    a,b,c=v(1,hi),v(2,hi),v(3,0)
    f=w(C(3))
    rate=.1*(1+a+b-a*b+c*(a*b+a+b-1))/(2*(f+sqrt(1.2)+(f-sqrt(1.2))*c*c))
    return h,rate,gap
def run(n=2,N=18,m=1,scale=1.,e=.01,noise=0.,dt=.05,T=200,seed=1):
    h,rate,gap=mesh(n,N);h*=scale
    args=(n,N,m,h,e,noise,dt,T,seed)
    each=subprocess.check_output([exe,*map(str,args)],text=True)
    rows=[]
    for line in each.splitlines():
        t,E,Q,P,pump,x,y,z,xb,yb,zb,Q12,Q3=map(float,line.split())
        other=max(0,P-pump**2-x*x-y*y-xb*xb-yb*yb-z*z-zb*zb)
        rows.append(dict(t=t,E=E,Q=Q,P=P,pump=pump,in12=x*x+y*y+xb*xb+yb*yb,target=z,negative=zb,others=other,Q12=Q12,Q3=Q3,excess=E-sqrt(1.2)*Q-.1))
    peak=max(rows,key=lambda r:r['target'])
    err=lambda f:max(abs(r[f]/rows[0][f]-1) for r in rows)
    detune=gap(4*sin(m*pi/N)**2/h**2)
    val=dict(args=args,detune=detune,rate=rate,driftE=err('E'),driftQ=err('Q'),peak=peak,end=rows[-1],rows=rows)
    print(args,'gain',round(rows[-1]['target']/e**2,6),'peak',*[round(peak[k],8) for k in ['t','target','in12','others']],'end',round(rows[-1]['target'],6),'drift',err('E'),err('Q'),flush=True)
    return val
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'sim'
    subprocess.run(['c++','-O3','-std=c++17',str(root/'sim.cpp'),'-o',str(exe)],check=True)
    data={'weak':run(),'zero':run(m=0),'half':run(dt=.025),'large':run(e=.1,T=1000),'strong':run(e=.2,T=500),'noise':run(e=.1,T=1000,noise=1e-4),'noise2':run(e=.1,T=1000,noise=.001,seed=2),'noise3':run(e=.1,T=1000,noise=.001,seed=3),
    'longhalf':run(e=.1,T=1000,dt=.025),'longzero':run(m=0,e=.1,T=1000),
    'detuned':run(e=.1,T=1000,scale=1.08),'near':run(e=.1,T=1000,scale=1.01),
    'wide':run(N=36,m=2,scale=mesh(2,18)[0]/mesh(2,36)[0],e=.1,T=700,noise=1e-4),
    'finelong':run(n=4,N=37,dt=.02,e=.1,T=700),
    'fine':run(n=4,N=37,dt=.02),'finezero':run(n=4,N=37,m=0,dt=.02),
    'fineweak':run(n=4,N=37,dt=.02,e=.002),'finefixed':run(n=4,N=37,dt=.02,scale=.25/mesh(4,37)[0])}
    assert max(t['driftE'] for t in data.values())<1e-5
    assert max(t['driftQ'] for t in data.values())<1e-10
    assert abs(data['fineweak']['end']['target']/.002**2-5.83147)<.001
    assert abs(data['longhalf']['peak']['target']-data['large']['peak']['target'])<1e-4
    assert data['large']['peak']['target']>5*data['detuned']['peak']['target']
    (root/'results.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
