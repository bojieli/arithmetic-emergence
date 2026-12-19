import json,math,cmath,model as m
from pathlib import Path
def make():
    rows=[]
    def add(group,s=72,n=4,N=1920,on=1,gamma=.032,blend=0,amp=1e-5,bg=0.,offset=0,impact=0.,phase=0.,low=False,series=0,role="vacuum",shift=0,background_width=120,reverse=0):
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
        if reverse:k=-k;va=-va;vb=-vb
        rows.append(dict(i=i,series=series,role=role,shift=shift,width=background_width,rev=reverse,group=group,s=s,n=n,N=N,J=J,k=k,on=on,gamma=gamma,blend=blend,eps=amp,bg=bg,
                 ax=N/2-64*va,ay=N/2-64*va,bx=N/2-64*vb+impact/math.sqrt(2),by=N/2-64*vb-impact/math.sqrt(2),phi=phi))
    for n,N in [(4,1920),(8,1920),(4,3840),(8,3840)]:
        idx=len(rows)//3
        for role,bg in (("vacuum",0.),("positive",.1),("negative",-.1)):
            add("anchor",series=idx,role=role,bg=bg,n=n,N=N)
    for idx,(n,N,s,g,off,phase,bg,w,d) in enumerate([
        (3,1920,64,.024,0,.32,.07,96,48),
        (6,2560,80,.048,0,-.25,.14,144,72),
        (10,2240,96,.024,1,.16,.20,108,54),
        (12,2560,112,.048,-1,.75,.20,150,75),
        (5,1920,88,-.032,0,-.45,.16,132,66),
        (7,2240,68,.064,2,.56,.12,96,48),
        (4,1920,84,.032,0,-.25,.10,120,60),
        (6,2560,80,0.,0,-.25,.14,144,72)
    ],4):
        for role,value,shift,rev in (("vacuum",0.,0,0),("positive",bg,0,0),("negative",-bg,0,0),
             ("forward",bg,d,0),("back",bg,-d,0),("reflected",bg,-d,1),("reflectedback",bg,d,1)):
            for amp in (4e-5,2e-5,8e-5):
                add("new" if g else "zero",s=s,n=n,N=N,gamma=g,amp=amp,bg=value,offset=off,phase=phase,series=idx,
                      role=role,shift=shift,background_width=w,reverse=rev)
    return rows
def line(r,base=False):
 keys='i s n N J k on gamma blend eps bg ax ay bx by phi'
 if not base:keys+=' shift width'
 return ' '.join(str(r[x]) for x in keys.split())+'\n'
if __name__=='__main__':
    a=make()
    Path('schedule.json').write_text(json.dumps(a,indent=2)+'\n')
    Path('inputs.txt').write_text(''.join(map(line,a)))
    reps=[r for r in a if r['group']=='anchor' or r['eps']==4e-5]
    Path('jetinputs.txt').write_text(''.join(map(line,reps)))
    Path('vacuum.txt').write_text(''.join(line(r,True) for r in reps if r['role']=='vacuum'))
