from pathlib import Path
import model as m,math,cmath,json
m.dim=3
def times(P):
    return sorted({0,*[1<<i for i in range(P.bit_length()) if (1<<i)<P],*[P*i//32 for i in range(1,33)]})
def make():
    rows=[]
    for n,N,q,P in [(32,20480,13,16384),(48,40960,17,24576)]:
        r=2*q
        step=2*m.pi/N
        K=m.K0/n**2;H=1+m.K0-K
        for A in [1e-6,2e-6]:
            B=100*A*A*cmath.exp(.37j)
            for law,name,g in [(0,'free',0.),(0,'full',.32),(1,'alt',.32*(K+25*H)/(4*K)),(2,'laplacian',.32),(3,'edges',.32),(4,'mixed',.32),(1,'alt_raw',.32)]:
                for drop in ([0,2*q,3*q] if g else [0]):
                    inp=[];indices=[q,r,2*q,3*q,4*q,2*q+r,2*r,5*q]
                    for k,a in [(q,A),(r,B)]:
                        _,p,_=m.eig(k*step,n,1)
                        y=a*p
                        inp+=[k,0,0,a.real,a.imag,y.real,y.imag]
                    vals=[P,len(rows),n,N,g,drop,law,*inp,*indices]
                    rows.append(dict(i=len(rows),n=n,N=N,P=P,q=q,r=r,name=name,A=A,law=law,g=g,drop=drop,indices=indices,inputs=vals))
    return rows
if __name__=='__main__':
    z=make()
    Path('inputs.txt').write_text(''.join(' '.join(map(str,r['inputs']))+'\n' for r in z))
    Path('schedule.json').write_text(json.dumps(z,indent=2)+'\n')
    print(len(z))
