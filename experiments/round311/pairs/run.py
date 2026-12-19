from coefficients import *
import sys
from functools import lru_cache
def peak(v):return max(map(abs,v))
@lru_cache(None)
def forecast(n,i,j,k,steps):
    r,t,p,S,ds,H,dh=get(n)
    M=[1.,1.,0.,-1.][i];a=j+1
    waves=[]
    for h,w in enumerate(r['modes']):
        level=0 if ((k==0 and h>0) or (k==1 and h==0)) else a
        waves.append(w[:3]+[level*z for z in w[3:]])
    c=test(dict(r,modes=waves,dress=False,forecast=[0.]),M)
    u,v,w=c['modal']
    out=2*u+c['beat']
    d,coef,drift=(ds,S,2*u) if k%2==0 else (dh,H,-v-w)
    coef*=a*a
    def point(P):
        if P==0:return 0j
        f=P/r['horizon']
        if steps==0 or M==0:
            return coef*cmath.exp(-.5j*d*(P-1))*math.sin(.5*P*d)/math.sin(.5*d)
        F=(drift-out)*f**3
        # Each subinterval integrates over j from -1/2 to P-1/2.
        Z=sum(cmath.exp(-1j*(d*P*z+F*z**3)) for z in ((h+.5)/steps-.5/P for h in range(steps)))
        return coef*P*Z/steps*cmath.exp(-1j*out*f**3)
    return [point(P) for P in r['periods']]
def measure(n,i):
    r,t,p,*_=get(n)
    raw=Path(f'raw{i}.txt' if n==32 else f'n{n}_{i}.txt')
    if not raw.is_file():return None
    data={}
    for line in raw.read_text().splitlines():
        a=line.split();assert len(a)==19 and int(a[0])==i
        j,P=map(int,a[1:3]);x,y,z,w=map(float,a[-4:])
        assert (j,P) not in data
        data[j,P]=(complex(z,w)-p.conjugate()*complex(x,y))/(p-p.conjugate())*cmath.exp(1j*t*P)
    assert len(data)==12*len(r['periods'])
    out={}
    for j in (0,1):
        records=[[data[j*6+h,P] for P in r['periods']] for h in range(6)]
        phases=[1,-1,1j,-1j]
        A=records[:2]
        A.append([sum(v)/4 for v in zip(*records[2:])])
        A.append([sum(h*z for h,z in zip(phases,v))/4 for v in zip(*records[2:])])
        err=peak(z-s-h.conjugate()*b for h,zs in zip(phases,records[2:]) for z,s,b in zip(zs,A[2],A[3]))
        out[j]=A,err
    return out
def pack(v):return [(x.real,x.imag) for x in v]
def evaluate(n):
    z=[]
    free=measure(n,1)
    for i in (0,2,3):
        obs=measure(n,i)
        if not obs:continue
        for j in range(2):
            A,err=obs[j]
            for k in range(4):
                pred=forecast(n,i,j,k,1024)
                rough=forecast(n,i,j,k,512)
                fixed=forecast(n,i,j,k,0)
                den=peak(pred);floor=20*peak(free[j][0][k]) if free else None
                e=lambda v:peak(x-y for x,y in zip(A[k],v))/den
                val=dict(n=n,i=i,a=j+1,k=k,peak=den,measured=peak(A[k]),floor=floor,resolved=den>floor if free else None,
                         err=e(pred),fixederr=e(fixed),convergence=peak(x-y for x,y in zip(pred,rough))/den,
                         reconstruction=err/peak(A[3]),pred=pack(pred),obs=pack(A[k]),fixed=pack(fixed))
                z.append(val)
            print(n,i,j+1,*[format(r['err'],'.5g') for r in z[-4:]],'fixed',*[format(r['fixederr'],'.5g') for r in z[-4:]],
                  'recon',format(val['reconstruction'],'.5g'))
    return z
if __name__=='__main__':
    z=sum([evaluate(n) for n in (32,48,60)],[])
    if '--partial' not in sys.argv:
        assert len(z)==72 and all(r['floor'] is not None for r in z)
        Path('results.json').write_text(json.dumps(z,indent=2,allow_nan=False)+'\n')
