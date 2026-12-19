from grids import *
from pathlib import Path
import json,itertools
def make():
 rows=[]
 def add(n,group='primary',rank=0,g=.32,A=1e-6,phase=0.,offset=0,dress=0):
    _,N,j,i,_=choices[n][rank]
    step=2*m.pi/N
    q=round((.2/n/math.sqrt(3))/step)
    k=j+offset
    ids=[q,k,-2*q-k]
    assert len({j%N for j in ids+[-x for x in ids]})==6
    d,C,D,Y,W=compute(n,q*step,k*step,g)
    P=[q,q,k,-2*q-k]
    U=0j
    for j in (1,2,3):
        z,w,_=Y[0,j];l,h=[i for i in range(4) if i and i!=j]
        v,u,_=Y[l,h]
        r=step*(P[0]+P[j])
        a,b,c,e=m.transfer(r,n,1);t=m.eig(r,n,1)[0]
        U+=.5*t/(8*(.2/n)**2*math.sin(t))*(2*c*z*v-2*b*w*u+(e-a)*(z*u+v*w))
    Cobs=C+(cmath.exp(-1j*d)-1)*U
    phi=-cmath.phase(Cobs)+phase
    amps=[A,.1*A,.1*A*cmath.exp(1j*phi)]
    modes=[]
    def push(t,i,j,x,y):modes.append([t,i,j,x.real,x.imag,y.real,y.imag])
    for i,j in enumerate(ids):push(j,i,3,amps[i],amps[i]*m.eig(step*j,n,1)[1])
    for i,j in [(0,1),(0,2),(0,3),(2,3)]:
        z,w,_=Y[i,j];u=max(i-1,0);v=j-1
        f=dress*amps[u]*amps[v]/(2 if u==v else 1)
        push(P[i]+P[j],u,v,f*z,f*w)
    coupled=amps[0]**2*amps[1]*amps[2]
    Z=Cobs*coupled
    rows.append(dict(dress=dress,ids=ids,beat=m.eig(q*2*step,n,1)[0]-2*m.eig(q*step,n,1)[0],i=len(rows),n=n,N=N,gamma=g,A=A,group=group,delta=d,modes=modes,
          coeff=[Z.real,Z.imag],analytic=[C.real,C.imag],correction=[U.real,U.imag],nondim=abs(Y[0,1][0])*A/2))
 choices={n:best(n) for n in [32,40,48,56,60]}
 for n in choices:
    for A in (1e-6,2e-6):add(n,A=A)
    add(n,'prepared',A=2e-6,dress=1)
    add(n,'phase',A=2e-6,phase=1.5)
    add(n,'negative',A=2e-6,g=-.32)
    add(n,'detuned',A=2e-6,offset=3)
    add(n,'volume',A=2e-6,rank=1)
    add(n,'free',A=2e-6,g=0.)
 return rows
if __name__=='__main__':
 rows=make()
 Path('schedule.json').write_text(json.dumps(rows,indent=2)+'\n')
 Path('inputs.txt').write_text(''.join(' '.join(map(str,[r['i'],r['n'],r['N'],r['gamma']]+sum(r['modes'],[])))+'\n' for r in rows))
