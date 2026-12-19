"""Continuum log rotor in symmetric gauge. Uses system LAPACK only."""
import math,ctypes as c,ctypes.util,json
from pathlib import Path
lib=c.CDLL(c.util.find_library("lapack") or '/System/Library/Frameworks/Accelerate.framework/Accelerate')
eigen=lib.dgeev_
a=.1
h=math.pi/6
def solve(r,s,d,m,l,N,A=1,vec=False,scale=1):
    B=r*h
    beta=(a+math.sqrt(a*a+B*B))/2
    om=math.sqrt(1+a+2*beta+s*B*B-a*math.log(A*A))
    b=beta*scale
    n=4*N
    M=(c.c_double*(n*n))()
    def put(row,col,z):M[row+n*col]=z
    for sign in (1,-1):
        p=(r+sign*d)*h
        C2=a*beta+p*p/4
        delta=(C2-b*b)/b
        for i in range(N):
            j=i+(0 if sign==1 else N)
            put(j,j+2*N,1.)
            put(j+2*N,j,(2*b+delta)*(2*i+1+abs(m))+sign*m*p+s*(p*p-B*B)+2*a*l-2*beta-a)
            if i+1<N:
                off=-delta*math.sqrt((i+1)*(i+1+abs(m)))
                put(j+2*N,j+1,off);put(j+1+2*N,j,off)
            put(j+2*N,j+sign*N,-a)
            put(j+2*N,j+2*N,-2*sign*om)
    orig=M[:] if vec else None
    D=c.c_double*n
    wr,wi=D(),D()
    VR=(c.c_double*(n*n if vec else 1))()
    W=(c.c_double*(n*16))()
    def I(x):return c.byref(c.c_int(x))
    info=c.c_int()
    eigen(b'N',b'V' if vec else b'N',I(n),M,I(n),wr,wi,None,I(1),VR,I(n),W,I(n*16),c.byref(info))
    assert info.value==0
    j=max(range(n),key=lambda j:wi[j])
    out=dict(r=r,s=s,d=d,m=m,l=l,N=N,A=A,scale=scale,growth=wi[j],freq=wr[j] if wi[j]>1e-8 else None)
    if vec and wi[j]>1e-8:
        z=complex(wr[j],wi[j])
        v=[complex(VR[n*j+k],VR[n*(j+1)+k]) for k in range(n)]
        norm=lambda v:math.sqrt(sum(abs(x)**2 for x in v))
        out['residual']=norm([sum(orig[i+n*k]*v[k] for k in range(n))-z*v[i] for i in range(n)])
        out['tail']=norm([v[N-1],v[2*N-1]])/norm(v[:2*N])
    return out
def main():
    from certificate import certify
    import subprocess,tempfile
    root=Path(__file__).resolve().parent
    spectrum=[]
    for r in (0,1,2,3,5):
        for s in (0,1):
            scan=[solve(r,s,d,m,l,10) for d in range(1,7) for m in range(-4,5) for l in range(4)]
            found=[x for x in scan if x['growth']>1e-6]
            for x in found:
                x['refined']=solve(r,s,x['d'],x['m'],x['l'],28,vec=True)
            spectrum.append(dict(r=r,s=s,total=len(scan),candidates=found))
            print(r,s,len(found),max([x['refined']['growth'] for x in found],default=0))
    refined=[solve(r,s,1,0,0,N,vec=True,scale=f) for r in (1,2) for s in (0,1)
             for N,f in [(8,1),(16,1),(32,1),(32,.8),(32,1.2)]]
    with tempfile.TemporaryDirectory() as td:
        exe=Path(td)/'step'
        subprocess.run(['c++','-O3','-std=c++17',str(root/'evolve.cpp'),'-o',exe],check=True)
        lines=iter(subprocess.check_output([exe],text=True).splitlines())
    time=[]
    for r in (1,2):
        for s in (0,1):
            for n in [8,16,32]:
                data=[list(map(float,next(lines).split())) for _ in range(301)]
                assert all(x[:4]==[r,s,n,i] for i,x in enumerate(data))
                slope=sum((t-225)*math.log(data[t][4]) for t in range(150,301))/sum(t*t for t in range(-75,76))
                gain=[x[4]/data[0][4] for x in data]
                time.append(dict(r=r,s=s,n=n,slope=slope,max_gain=max(gain),gain=gain[::25]))
                print(r,s,n,slope,max(gain))
    assert next(lines,None) is None
    for x in time:
        y=next(y for y in refined if y['N']==32 and y['r']==x['r'] and y['s']==x['s'])
        if x['n']==32 and y['growth']>0:assert abs(x['slope']-y['growth'])<.0001
    out=dict(certificates={str((r,s)):certify(r,s) for r,s in [(1,0),(1,1),(2,1)]},
             spectrum=spectrum,refined=refined,time=time)
    (root/'results.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
if __name__=='__main__': main()
