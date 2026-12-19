"""Blind two-way triangulation. Python 3.10+; standard library only."""
from pathlib import Path
import random, math as m, json, itertools, statistics as st, cmath
seed=199567
rng=random.Random(seed)
# The marked subset is specified only by detector IDs.
X=[(0,0,0),(1300,200,300),(100,1450,350),(400,300,1550)]
while len(X)<24:
    q=tuple(rng.randrange(-450,1551) for j in range(3))
    if min(m.dist(q,p) for p in X)>500:X.append(q)
train=[(i,j) for i,j in itertools.combinations(range(len(X)),2) if i<4]
test=[(i,j) for i,j in itertools.combinations(range(len(X)),2) if i>=4]
def mode(r):return 1+(m.tau*r/12)**2
def geom(a,b):
    d=m.dist(a,b)
    return d,[(x-y)/d for x,y in zip(a,b)]
def solve_ray(u,h,w,r):
    # u points along group velocity. p is omega times the speed.
    K=w*w-mode(r)
    assert K>0 and h*m.sqrt(K)<1
    lo,hi=0.,m.sqrt(K)
    for _ in range(52):
        p=(lo+hi)/2
        y=sum(2*(p*z)**2/(1+m.sqrt(1-(h*p*z)**2)) for z in u)
        if y>K: hi=p
        else:lo=p
    assert abs(y-K)<1e-12
    return p/w, sum(z*m.asin(h*p*z)/h for z in u) if h else p
from functools import lru_cache
@lru_cache(None)
def time(a,b,h,w,r):
    d,u=geom(a,b)
    return 2*d/solve_ray(u,h,w,r)[0]
# Inverse problem. Only pair timing lists, frequencies and IDs enter.
def solve(A,b):
    a=[list(row)+[x] for row,x in zip(A,b)]
    for i in range(len(a)):
        j=max(range(i,len(a)),key=lambda k:abs(a[k][i]))
        a[i],a[j]=a[j],a[i]
        a[i]=[x/a[i][i] for x in a[i]]
        for j in range(len(a)):
            if i!=j:a[j]=[x-a[j][i]*y for x,y in zip(a[j],a[i])]
    return [r[-1] for r in a]
def estimate(times,freq,degree):
    # Regress (2/T)^2 onto 1,1/omega^2,omega^2.
    Y=[(2/t)**2 for t in times]
    A=list(zip(*[[1,1/w**2,w*w][:degree+1] for w in freq]))
    def dot(a,b):return sum(x*y for x,y in zip(a,b))
    coef=solve([[dot(a,b) for a in A] for b in A],[dot(a,Y) for a in A])
    a,b=coef[:2];c=coef[2] if degree==2 else 0.
    s=m.sqrt(a*a-4*b*c)
    return 1/m.sqrt(s),-2*b/(a+s),-c/s
def reconstruct(dist,N):
    def d(i,j):
        if i==j:return 0.
        return dist[min(i,j),max(i,j)]
    out=[[0.]*3]
    for i in range(1,N):
        p=[0.]*3
        for j in range(1,min(i,4)):
            inner=.5*(d(0,i)**2+d(0,j)**2-d(i,j)**2)
            p[j-1]=(inner-sum(x*y for x,y in zip(p,out[j])))/out[j][j-1]
        if i<4:p[i-1]=m.sqrt(d(0,i)**2-sum(x*x for x in p))
        out.append(p)
    return out
def summarize(a):return dict(rms=m.sqrt(st.mean(x*x for x in a)),max=max(map(abs,a)))
def score(times,freq,degree,r,h):
    obs={ij:estimate(t,freq,degree) for ij,t in times.items()}
    d={ij:pair[0] for ij,pair in obs.items()}
    P=reconstruct(d,len(X))
    M=st.median(p[1] for p in obs.values());mhat=m.sqrt(max(M,0.))
    err=[d[i,j]/m.dist(X[i],X[j])-1 for i,j in train]
    hold=[m.dist(P[i],P[j])/m.dist(X[i],X[j])-1 for i,j in test]
    w=4.1
    t=[2*m.dist(P[i],P[j])/m.sqrt(1-(mhat/w)**2)/time(X[i],X[j],h,w,r)-1 for i,j in test]
    # Infer the unknown quartic anisotropy in the reconstructed frame.
    def basis(i,j):
        x,y,z=geom(P[i],P[j])[1]
        return [x**a*y**b*z**(4-a-b) for a in range(5) for b in range(5-a)]
    A=list(zip(*(basis(i,j) for i,j in train)))
    Y=[obs[ij][2] for ij in train]
    def dot(a,b):return sum(x*y for x,y in zip(a,b))
    theta=solve([[dot(a,b) for a in A] for b in A],[dot(a,Y) for a in A])
    tc=[]
    for i,j in test:
        v2=(1-M/w**2)*(1-dot(theta,basis(i,j))*(w**2-M))
        tc.append(2*m.dist(P[i],P[j])/m.sqrt(v2)/time(X[i],X[j],h,w,r)-1)
    return dict(corrected_time=summarize(tc),negative_mass2=sum(p[1]<0 for p in obs.values()),mass=mhat,mass_error=mhat/m.sqrt(mode(r))-1,train=summarize(err),test=summarize(hold),time4_1=summarize(t))
freq=[2.3,2.7,3.4,4.7]
rows=[]
for r in [0,1,3]:
    for h in [.2,.1,.05,.025,.0125,0]:
        tt={ij:[time(X[ij[0]],X[ij[1]],h,w,r) for w in freq] for ij in train}
        for order in [1,2]:
            result=score(tt,freq,order,r,h)
            rows.append(dict(h=h,r=r,order=order,**result))
            print(r,h,order,result['test']['rms'],result['mass_error'],result['time4_1']['rms'])
            if not h:assert result['test']['max']<1e-11
noise=[]
h=.1;r=1
tt={ij:[time(X[ij[0]],X[ij[1]],h,w,r) for w in freq] for ij in train}
for sd in [1e-5,1e-4,1e-3]:
    results=[]
    for i in range(40):
        t={ij:[t*(1+rng.gauss(0,sd)) for t in rec] for ij,rec in tt.items()}
        v=score(t,freq,2,r,h)
        results.append([v['test']['rms'],v['corrected_time']['rms'],v['mass_error']])
    noise.append(dict(sd=sd,mean=list(map(st.mean,zip(*results))),runs=results))
    print('noise',sd,noise[-1]['mean'])
# Four coplanar anchors. Reflect one detector. The sign of the normal direction is invisible.
A=[(0,0,0),(1000,0,0),(0,1200,0),(1400,1100,0)]
X1=(300,500,600);X2=(300,500,-600);Y=(1000,700,800)
assert all(time(a,X1,h,w,r)==time(a,X2,h,w,r) for a in A for w in freq)
deg=dict(d1=m.dist(Y,X1),d2=m.dist(Y,X2),t1=time(Y,X1,h,4.1,r),t2=time(Y,X2,h,4.1,r))
print('degenerate',deg)
# Finite-bandwidth test of two-way packet group delay with an ideal frequency-preserving return.
def peak(a,b,h,w,r,sigma,M):
    d,u=geom(a,b)
    t0=time(a,b,h,w,r)
    samples=[]
    for i in range(-M,M+1):
        x=6*i/M
        dw=x*sigma
        k=solve_ray(u,h,w+dw,r)[1]
        samples.append((dw,cmath.exp(-x*x/2+1j*(2*d*k-dw*t0))))
    def power(t):return abs(sum(am*cmath.exp(-1j*f*t) for f,am in samples))**2
    x=max(range(-30,31),key=lambda j:power(j/(10*sigma)))
    assert abs(x)<30
    l=(x-1)/(10*sigma);z=(x+1)/(10*sigma)
    for _ in range(46):
        i=(2*l+z)/3;j=(l+2*z)/3
        if power(i)<power(j):l=i
        else:z=j
    return (l+z)/2/t0
packets=[]
for ij in [train[0],train[38],test[9],test[127]]:
    for w in freq:
        for sigma in (.01,.03):
            p,q=[peak(X[ij[0]],X[ij[1]],h,w,r,sigma,M) for M in (48,96)]
            packets.append(dict(pair=ij,w=w,sigma=sigma,delay_error=q,grid_change=abs(p-q)))
assert max(x['grid_change'] for x in packets)<5e-8
print('packet max error',[(s,max(abs(x['delay_error']) for x in packets if x['sigma']==s)) for s in (.01,.03)])
for row in rows:
    if row['r']==1 and row['order']==2:print('model',row['h'],row['corrected_time']['rms'])
assert all(x['negative_mass2']==0 for x in rows if x['order']==2)
out=dict(seed=seed,positions=X,freq=freq,fit_edges=len(train),holdout_edges=len(test),rows=rows,noise=noise,degenerate=deg,packet_checks=packets)
Path('results.json').write_text(json.dumps(out,indent=1)+'\n')
