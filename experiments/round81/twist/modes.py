"""No-source first variation around the large checker and comparison with driven variance."""
from pathlib import Path
from metrics import *
import json
dt=.2;A=84.79318771573914
def der(u):return .1*math.log(u*u)-.8
def F(u):return u*(.1*math.log(u*u)-1)
def checker():
    U=[A,A]
    for t in range(256):
        u=U[-1]
        U.append(2*u-U[-2]+dt**2*(-12*(1+K)*u+F(u)))
    return U[1:]
def monodromy(U):
    a,b,c,d=1.,0.,0.,1.
    for u in U[:4]:
        r=2+dt**2*der(u)
        a,b,c,d=r*a-c,r*b-d,a,b
    return dict(trace=a+d,entries=[a,b,c,d],det=a*d-b*c)
def response(q,b,U):
    v=[1.]*5;p=[0.]*5
    seq=[]
    for t in range(256):
        W=[2*v[x]-p[x]+dt**2*(der(U[t])*v[x]+K*(v[(x+1)%5]+v[x-1]-2*v[x]+2*(math.cos(math.tau*(q*x-b)/5)-1)*v[x])) for x in P]
        p,v=v,W
        seq.append(v[0])
    return dict(final=seq[-1],variance=.5e-4*statistics.mean(z*z for z in seq[216:]),maximum=max(map(abs,seq)))
def calculate(G):
    U=checker();out=dict(trace=monodromy(U),checker_magnitudes=list(map(abs,U[:4])),
            max_period_error=max(abs(x+y) for x,y in zip(U[4:],U[:-4])),scores=[])
    for g in G:
        q=g['q']
        for b in (0,1,2):
            t=next(t for t in g['trials'] if t['a']==-1 and t['b']==b)
            measured=statistics.mean(t[s]['late']['field'] for s in ('1','-1'))
            v=response(q,b,U)
            out['scores'].append(dict(q=q,b=b,measured=measured,rel=abs(v['variance']/measured-1),**v))
    return out
if __name__=='__main__':
    out=calculate(json.loads(Path('results.json').read_text())['groups'])
    Path('modes.json').write_text(json.dumps(out,indent=1)+'\n')
    print(out['trace'],out['max_period_error'])
    for t in out['scores']:print(t['q'],t['b'],'%.6g %.6g %.3g'%(t['variance'],t['measured'],t['rel']))
