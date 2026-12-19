import json,math,cmath,model as m
from pathlib import Path
def make():
    rows=[]
    def add(group,s=72,n=4,N=1920,on=1,gamma=.032,blend=0,amp=1e-5,bg=0.,offset=0,impact=0.,phase=0.,low=False):
        i=len(rows)
        root=m.resonance(n,on)
        k=round(N*(.048 if low else root)/(2*math.pi))+offset
        q=2*math.pi*k/N
        v=lambda p:(m.eig(p+1e-6,n,on)[0]-m.eig(p-1e-6,n,on)[0])/4e-6
        va,vb=v(q),v(-2*q)
        delta=m.predict(q,n,on,gamma,blend)[0]
        Ref=m.predict(m.resonance(n,1),n,1,abs(gamma) or .032,blend)[3]
        phi=-cmath.phase(Ref)+phase+(0 if low else 64*delta)
        J=math.ceil(5*N/(2*math.pi*s))
        assert 3*J<2*k and 6*(2*k+J)<N
        rows.append(dict(i=i,group=group,s=s,n=n,N=N,J=J,k=k,on=on,gamma=gamma,blend=blend,eps=amp,bg=bg,
                 ax=N/2-64*va,ay=N/2-64*va,bx=N/2-64*vb+impact/math.sqrt(2),by=N/2-64*vb-impact/math.sqrt(2),phi=phi))
    for n,N in ((4,1920),(8,1920),(4,3840),(8,3840)):
        for gamma in (.032,.016,0.):
            for eps in ((1e-5,2e-5,4e-5) if gamma else (1e-5,4e-5)):
                for bg in (0.,.1,-.1):add('mixed',n=n,N=N,amp=eps,gamma=gamma,bg=bg)
    return rows
def line(r):
 return ' '.join(str(r[x]) for x in 'i s n N J k on gamma blend eps bg ax ay bx by phi'.split())+'\n'
if __name__=='__main__':
    a=make()
    Path('schedule.json').write_text(json.dumps(a,indent=2)+'\n')
    Path('inputs.txt').write_text(''.join(map(line,a)))
