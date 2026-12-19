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
    for s in (36,72,120):
        for amp in (1e-5,2e-5):add('primary',s=s,amp=amp)
    for bg in (.001,-.001,.01,-.01,.1,-.1):add('mixed',bg=bg)
    for a in (math.pi/2,math.pi):add('phase',phase=a)
    for n in (2,8):add('resolution',n=n)
    add('onefour',blend=1)
    add('negative',gamma=-.032)
    add('weak',gamma=.001)
    add('zero',gamma=0.)
    add('nopump',on=0)
    add('detune',offset=-7)
    add('detune',offset=7)
    add('miss',impact=360.)
    add('low',s=192,low=True)
    add('low',s=240,low=True)
    add('volume',s=120,N=3840)
    return rows
def line(r):
 return ' '.join(str(r[x]) for x in 'i s n N J k on gamma blend eps bg ax ay bx by phi'.split())+'\n'
if __name__=='__main__':
    a=make()
    Path('schedule.json').write_text(json.dumps(a,indent=2)+'\n')
    Path('inputs.txt').write_text(''.join(map(line,a)))
