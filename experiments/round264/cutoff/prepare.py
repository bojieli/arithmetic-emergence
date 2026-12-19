from certificate import beta
import model as m,json,math,cmath,itertools
from pathlib import Path
m.dim=3
def make():
 rows=[]
 def add(n,group='primary',N=655360,gamma=.032,level=1e-8,phase=0.,shift=False,blend=0,P=2048):
    step=2*m.pi/N
    q=round((.2/n/math.sqrt(3))/step)
    if shift:k=round((m.pi-.02)/step)-q//2
    elif n<=31:k=round((m.pi-beta(n))/step)
    else:k=N//2-q//2-4
    indices=[q,k,-k-q]
    assert len(set(j%N for j in indices+[-j for j in indices]))==6
    closures=[v for v in itertools.product(indices+[-j for j in indices],repeat=3) if sum(v)%N==0]
    assert len(closures)==12
    sy=[m.symbols(step*j,n) for j in indices]
    modes=[m.eig(step*j,n,1) for j in indices]
    S=sum(a*b*c for a,b,c in zip(*(u[2] for u in modes)))
    V=-(abs(gamma) or .032)*math.prod(x[2] for x in sy)*sum(x[blend] for x in sy)
    alpha=sum(u[0] for u in modes)
    C=1j*alpha/4*n*n*V*S
    phi=-cmath.phase(C)+phase
    scales=[math.sqrt(level/(t*p.imag/(2*(.2/n)**2))) for t,p,x in modes]
    Z=C*gamma/(abs(gamma) or .032)*math.prod(scales)*cmath.exp(1j*phi)
    rows.append(dict(i=len(rows),n=n,N=N,group=group,gamma=gamma,level=level,blend=blend,P=P,
       indices=indices,phi=phi,amps=scales,prev=[[p.real,p.imag] for t,p,x in modes],
       coeff=[Z.real,Z.imag],delta=alpha-2*m.pi,
       fractions=[t/alpha for t,p,x in modes],physical=math.sqrt(3)*step*q/(.2/n),filter=math.prod(x[2] for x in sy)))
 for n in [1,2,4,8,16,24,30,31,32,33,40,64]:add(n)
 for n in [4,16,31,32,64]:add(n,'zero',gamma=0.)
 for n in [16,24,30,31,32,33,40,64]:add(n,'shift',shift=True)
 for n in [4,16,31,32]:
    add(n,'volume',N=1310720)
    add(n,'amplitude',level=2.5e-9)
    add(n,'phase',phase=m.pi/2)
    add(n,'negative',gamma=-.032)
    add(n,'onefour',blend=1)
 for n in (30,31,32,33):add(n,'long',P=16384)
 return rows
def line(r):return ' '.join(map(str,[r[k] for k in ('i','n','N','blend','P','gamma','phi')]+r['indices']+r['amps']+sum(r['prev'],[])))+'\n'
if __name__=='__main__':
 rows=make()
 Path('schedule.json').write_text(json.dumps(rows,indent=2)+'\n')
 Path('inputs.txt').write_text(''.join(map(line,rows)))
