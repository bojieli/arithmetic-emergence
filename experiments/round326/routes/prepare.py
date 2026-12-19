from pathlib import Path
import model as m,math,cmath,json
m.dim=3
P=16384
times=sorted({0,*[1<<i for i in range(14)],*[P*i//32 for i in range(1,33)]})
def make():
    rows=[]
    for n,N,x in [(32,20480,13),(48,40960,17)]:
        for group,q,diff in [('base',x,0),('reflect',-x,0),('triple',3*x,0),('detune+',x,1),('detune-',x,-1)]:
            r=2*q+diff
            step=2*m.pi/N
            for level in [1,2]:
                A=level*2e-6;B=100*A*A*cmath.exp(.37j)
                for g,drop in [(0.,0),(.32,0)]+([] if group=='reflect' else [(.32,2*q),(.32,3*q)]+([(.32,q+r)] if diff else [])):
                    inp=[];indices=[q,r,2*q,3*q,4*q,2*q+r,2*r,5*q]
                    for k,a in [(q,A),(r,B)]:
                        _,p,_=m.eig(k*step,n,1)
                        y=a*p
                        inp+=[k,0,0,a.real,a.imag,y.real,y.imag]
                    vals=[P,len(rows),n,N,g,drop,*inp,*indices]
                    rows.append(dict(i=len(rows),n=n,N=N,q=q,r=r,group=group,diff=diff,level=level,gamma=g,drop=drop,indices=indices,inputs=vals))
    return rows
if __name__=='__main__':
    z=make()
    Path('inputs.txt').write_text(''.join(' '.join(map(str,r['inputs']))+'\n' for r in z))
    Path('schedule.json').write_text(json.dumps(z,indent=2)+'\n')
    print(len(z),len(times))
