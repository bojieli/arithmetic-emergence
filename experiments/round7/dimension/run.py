import subprocess,tempfile,math,json
from pathlib import Path
from math import comb,log2,sin,pi
from collections import Counter
with tempfile.TemporaryDirectory() as t:
    exe=t+'/walk'
    subprocess.run(['c++','-O3','-std=c++17','walk.cpp','-o',exe],check=True)
    data=subprocess.check_output([exe],text=True)
periods=[0,1,2,4,8,16,32,64]
H=[[1.]*8];error=0.
for line in data.splitlines():
    n,mass,*r=map(float,line.split())
    error=max(error,abs(mass-1))
    assert n==len(H);H.append(r)
assert error<1e-12
W=[comb(2*n,n)/4**n for n in range(257)]
def prob(n,j):
    return math.fsum(comb(n,k)*2**k/3**n*H[k][j]*W[n-k] for k in range(n+1))
V={p:[1] for p in periods}
for r in range(1,257):
    hist=Counter()
    for x in range(r+1):
        for y in range(r-x+1):
            a=x+y+(r-x-y)//2
            i=max(x,min(a-y,a//2))
            hist[2*i*(a-i)-x*y+1]+=(2 if x else 1)*(2 if y else 1)
    for p,values in V.items():
        h=sum(n*(min(w,p) if p else w) for w,n in hist.items())
        values.append(h+values[-1])
# Above values are cumulative H balls. For W displacement +/- use current and previous sums.
for p,a in V.items():V[p]=[1]+[a[i]+a[i-1] for i in range(1,len(a))]
def validate():
    s={(0,0,0,0):1}
    err=0
    for n in range(11):
        for j,p in enumerate(periods):
            collapse={(x,y,z%p if p else z,w) for x,y,z,w in s}
            assert len(collapse)==V[p][n]
            r=sum(cnt for (x,y,z,w),cnt in s.items() if x==y==w==0 and (z%p if p else z)==0)/12**n
            err=max(err,abs(prob(n,j)-r))
        t=Counter()
        for (x,y,z,w),cnt in s.items():
            t[x,y,z,w]+=6*cnt
            for d in [-1,1]:
                t[x+d,y,z,w]+=cnt;t[x,y+d,z+d*x,w]+=cnt;t[x,y,z,w+d]+=cnt
        s=t
    assert err<1e-13
    return err
summary={'mass_error':error,'direct_return_error':validate(),'periods':{}}
for j,p in enumerate(periods):
    row={}
    row['volume']={r:[V[p][r],log2(V[p][2*r]/V[p][r])] for r in [2,4,8,16,32,64,128]}
    row['diffusion']={n:[prob(n,j),2*log2(prob(n,j)/prob(2*n,j))] for n in [8,16,32,64,128]}
    if p:
        row['r_first_alias']=next(r for r in range(257) if V[p][r]<V[0][r])
        row['n_first_alias']=next(2*s for s in range(100) if s*s//4>=p)
    print(p,row.get('r_first_alias'),row.get('n_first_alias'),*[round(r[1],4) for r in row['volume'].values()],'|',*[round(r[1],4) for r in row['diffusion'].values()])
    summary['periods'][p]=row
# Cubic non-lazy balanced counts. Split off W and rotate XY by 45 degrees.
w=[1.]
for k in range(1,4097):w.append(w[-1]*(2*k-1)/(2*k))
def weights(n,a,b):
    j=(n+1)*a//(a+b)
    row=[0.]*(n+1);row[j]=1.
    for i in range(j-1,-1,-1):row[i]=row[i+1]*(i+1)*b/((n-i)*a)
    for i in range(j+1,n+1):row[i]=row[i-1]*(n-i+1)*a/(i*b)
    return row,math.fsum(row)
def cubic(n):
    B,S=weights(n,1,1)
    tot=[]
    for i in range(0,n+1,2):
        if B[i]<1e-40:continue
        c,s=weights(i,1,2)
        tot.append(B[i]*math.fsum(c[j]*w[j//2]*w[(i-j)//2]**2 for j in range(0,i+1,2))/s)
    return math.fsum(tot)/S
for n in (32,64,128,256):assert abs(cubic(n)/prob(n,1)-1)<1e-12
C={n:cubic(n) for n in [512,1024,2048,4096,8192]}
for p,row in summary['periods'].items():
    if not p: continue
    row['late']={}
    for n in [512,1024,2048,4096]:
        def epsilon(n):
            if p==1:return 0.
            u=2*sin(pi/p)
            return (p-1)*math.exp(-n*u/(12*(1+u)))/C[n]
        base=2*log2(C[n]/C[2*n])
        row['late'][n]=[base-2*log2(1+epsilon(2*n)),base+2*log2(1+epsilon(n))]
    print(p,row['late'][4096])

Path('results.json').write_text(json.dumps(summary,indent=2)+'\n')
