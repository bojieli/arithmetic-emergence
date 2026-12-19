from modes import *
import json
from pathlib import Path
def make():
 N=20895;n=32;step=2*m.pi/N
 q=12*step;k=10319*step
 ref=Decomposition(n,q,k,.32)
 beat=ref.free[0,1][1]-ref.free[0,1][0]
 horizon=round(m.pi/abs(beat))
 phi=-cmath.phase(ref.alt)
 null=m.pi/2-cmath.phase(ref.predict(horizon))
 entries=[]
 def add(group,A=1e-7,angle=phi,gamma=.32,dress=0,offset=0):
    ids=[12,10319+offset,-10343-offset]
    periods=sorted({0,*[1<<j for j in range(horizon.bit_length())],*[horizon*j//32 for j in range(1,33)]})
    model=Decomposition(n,q,step*ids[1],gamma)
    modal=[A,.1*A,.1*A*cmath.exp(1j*angle)]
    gain=2*modal[0]**2*modal[1]*modal[2]
    Y=model.corrections
    w=[]
    def push(k,i,j,x,y):w.append([k,i,j,x.real,x.imag,y.real,y.imag])
    for i,j in enumerate(ids):push(j,i,3,modal[i],modal[i]*m.eig(step*j,n,1)[1])
    for i,j in [(0,1),(0,2),(0,3),(2,3)]:
        x,y,_=Y[i,j];u=max(i-1,0);v=j-1
        f=dress*modal[u]*modal[v]/(2 if u==v else 1)
        push(ids[u]+ids[v],u,v,f*x,f*y)
    model.prepared=True
    prepared=[(gain*model.predict(t)).real for t in periods]
    model.prepared=bool(dress)
    forecast=[(gain*model.predict(t)).real for t in periods]
    entries.append(dict(i=len(entries),group=group,A=A,n=n,N=N,gamma=gamma,dress=dress,horizon=horizon,periods=periods,
             modes=w,beat=beat,delta=model.delta,phi=angle,prepared=prepared,forecast=forecast))
 add('primary')
 add('double',2e-7)
 add('phase',angle=null)
 add('free',gamma=0.)
 add('prepared',dress=1)
 add('detuned',offset=3)
 return entries
if __name__=='__main__':
 entries=make()
 Path('schedule.json').write_text(json.dumps(entries,indent=2)+'\n')
 Path('inputs.txt').write_text(''.join(' '.join(map(str,[r[k] for k in ('horizon','i','n','N','gamma')]+sum(r['modes'],[])))+'\n' for r in entries))
 for r in entries:print(r['group'],r['horizon'],r['delta'],r['forecast'][-1],r['prepared'][-1])
