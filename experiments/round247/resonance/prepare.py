import model as m
import math,cmath,json
from pathlib import Path
def make():
    rows=[]
    for d,n in ((2,4),(3,1),(3,4)):
        m.dim=d
        q0=m.resonance(n,1)
        def add(group,N=327680,eps=1e-5,gamma=.032,blend=0,on=1,off=0,phase=0.):
            v=m.predict(q0,n,1,abs(gamma) or .032,blend)[3]
            phi=-cmath.phase(v)+phase
            k=round(m.resonance(n,on)*N/(2*m.pi))+off
            q=2*m.pi*k/N
            delta,S,V,C=m.predict(q,n,on,gamma,blend)
            a=m.eig(q,n,on)[1];b=m.eig(-2*q,n,on)[1]
            rows.append(dict(i=len(rows),group=group,d=d,n=n,N=N,eps=eps,gamma=gamma,blend=blend,on=on,k=k,phi=phi,
                     a=[a.real,a.imag],b=[b.real,b.imag],q=q,q0=q0,delta=delta,C=[C.real,C.imag],ref=abs(v)))
        for eps in (5e-6,1e-5):add('primary',eps=eps)
        for N in [320,1280,5120,20480,81920,1310720]:add('volume',N=N)
        for angle in (math.pi/2,math.pi):add('phase',phase=angle)
        for g in (-.032,.001,.096):add('strength',gamma=g)
        add('zero',gamma=0.)
        add('onefour',blend=1)
        add('nopump',on=0)
        for s in (-128,128):add('detune',off=s)
    return rows
if __name__=='__main__':Path('schedule.json').write_text(json.dumps(make(),indent=2)+'\n')
