"""Python 3 with a C++17 compiler. No third-party packages."""
import os, subprocess, tempfile, json, math, random
from pathlib import Path
from itertools import product
cpp=r"""
#include <cmath>
#include <complex>
#include <cstdio>
#include <vector>
using namespace std;
using Z=complex<double>;
int main(){
    int M,P,m,end,period,a,b,c,x,y,z,t,cut;
    double A,px,py,pz,g,h,bias;
    while(scanf("%d%d%d%d%d%d%d%d%d%d%d%d%d%lf%lf%lf%lf%lf%lf%lf",&M,&P,&m,&end,&period,&a,&b,&c,&x,&y,&z,&t,&cut,&A,&px,&py,&pz,&g,&h,&bias)==20){
        int N=P*M;
        vector<Z> u(4*N),v(4*N),f(4*N),e(M),r(P),out(P),scratch(P);
        double dt=1./m,k=P*P/144.;
        for(int j=0;j<M;j++)e[j]=polar(1.,2*acos(-1.)*j/M);
        for(int j=0;j<P;j++)r[j]=polar(1.,2*acos(-1.)*j/P);
        for(int d=0;d<M;d++)for(int j=0;j<P;j++){
            int i=d*P+j;
            Z X=A*(polar(1.,px)*e[x*d%M]*r[(P+a)*j%P]+polar(1.,py)*e[y*d%M]*r[(P+b)*j%P]);
            Z Y=A*polar(1.,pz)*e[z*d%M]*r[(P+c)*j%P];
            u[i]=1.+X;u[i+N]=1.-X;u[i+2*N]=1.+Y;u[i+3*N]=1.-Y;
        }
        for(int step=0;step<=end;step++){
            if(step%period==0 && step){
                for(int i=2*N;i<4*N;i++)printf(" %.15g %.15g",u[i].real(),u[i].imag());
                puts("");
            }
            if(step==end)break;
            for(int n=0;n<4;n++){
                int o=n*N,first=n<2?2*N:0;
                for(int d=0;d<M;d++){
                    int up=(d+1==M?1-M:1)*P,dn=(d==0?M-1:-1)*P;
                    for(int j=0;j<P;j++){
                        int i=o+d*P+j,l=first+d*P+j;Z w=u[i];
                        f[i]=k*(u[i+(j==P-1?1-P:1)]+u[i+(j? -1:P-1)]-2.*w)
                            +h*(u[i+up]+u[i+dn]-2.*w)
                            +g*(u[l]+u[l+N]-2.*w)+((n==0||n==2)?g*bias:0.)*(u[l]-w)
                            -w*(1.3-.1*log(max(norm(w),1.e-200)));
                    }
                }
                if(cut)for(int l:{cut,M-cut}){
                    fill(scratch.begin(),scratch.end(),Z{});
                    for(int d=0;d<M;d++){
                        Z q=conj(e[l*d%M])/double(M);
                        for(int j=0;j<P;j++)scratch[j]+=q*f[o+d*P+j];
                    }
                    for(int d=0;d<M;d++){
                        Z q=e[l*d%M];
                        for(int j=0;j<P;j++)f[o+d*P+j]-=q*scratch[j];
                    }
                }
            }
            if(!step)for(int i=0;i<4*N;i++)v[i]=u[i]*Z(1,-dt*sqrt(1.3))+.5*dt*dt*f[i];
            for(int i=0;i<4*N;i++)v[i]=2.*u[i]-v[i]+dt*dt*f[i];
            u.swap(v);
        }
    }
}"""
tmp=tempfile.TemporaryDirectory()
exe=Path(tmp.name)/"test"
subprocess.run([os.environ.get("CXX","c++"),"-std=c++17","-O3","-x","c++","-","-o",exe],text=True,input=cpp,check=True)
def setup(labels,A=.45,T=16,cut=0,g=.5,h=.25,bias=0.,P=48,m=16,phase=(0,0,0),tags=(1,4,2),M=23,period=None):
    return (M,P,m,int(T*m),period or int(T*m),*labels,*tags,sum(tags)%M,cut,A,*phase,g,h,bias)
def run(jobs):
    data=''.join(' '.join(map(str,row))+'\n' for row in jobs)
    rows=iter(subprocess.check_output([exe],input=data,text=True).splitlines())
    out=[]
    for job in jobs:
        series=[]
        for _ in range(job[3]//job[4]):
            r=list(map(float,next(rows).split()))
            series.append([complex(x,y) for x,y in zip(r[::2],r[1::2])])
        out.append(series)
    assert next(rows,None) is None
    return out
import cmath
from functools import lru_cache
def ex(t): return cmath.exp(1j*math.tau*t)
def solve(a,b):
    m=[v[:]+[z] for v,z in zip(a,b)]
    for i in range(len(b)):
        k=max(range(i,len(b)),key=lambda j:abs(m[j][i]))
        m[i],m[k]=m[k],m[i]
        m[i]=[x/m[i][i] for x in m[i]]
        for j in range(len(b)):
            if j!=i:
                m[j]=[x-m[j][i]*y for x,y in zip(m[j],m[i])]
    return [row[-1] for row in m]
def harmonics(n):
    return {(a+4*b+2*c)%23 for a,b,c in product(range(-n,n+1),repeat=3)
            if (a+b)%2==0 and c%2 and abs(a)+abs(b)+abs(c)<=n}
def dot(x,y):return sum(a*b for a,b in zip(x,y))
first,third=harmonics(1),harmonics(3)
@lru_cache(None)
def weights(D,kind='optimized'):
    target=[ex(7*d/23) for d in D]
    if kind=='flat': return [x.conjugate()/len(D) for x in target]
    # Minimize assumed leakage with unit response at tag 7.
    power=[(1 if k in first else .01 if k in third else .0001)**2 for k in range(23)]
    mat=[[sum(power[k]*ex((d-e)*k/23) for k in range(23) if k!=7) + 1e-9*(d==e)
          for e in D] for d in D]
    w=[z.conjugate() for z in solve(mat,target)]
    norm=dot(w,target)
    return [z/norm for z in w]
@lru_cache(None)
def templates(J):
    return [[ex(-j*r/48) for j in J] for r in range(48)]
def detector(data,D,J,kind='optimized',sigma=0.,noise=None,mode='pixel',local=False,truth=None):
    w=weights(D,kind)
    y=[0j]*len(J)
    for d,z in zip(D,w):
        q=d*48
        if mode=='row' and sigma: z*=cmath.exp(1j*noise.gauss(0,sigma))
        for i,j in enumerate(J):
            u,v=data[q+j],data[23*48+q+j]
            if sigma and mode=='pixel':
                u*=cmath.exp(1j*noise.gauss(0,sigma))
                v*=cmath.exp(1j*noise.gauss(0,sigma))
            if local:
                if mode=='pair':
                    rot=ex(noise.random())
                    u*=rot
                    v*=rot
                ref=(u+v).conjugate()/max(abs(u+v),1e-90)
            else:
                ref=1
            y[i]+=z*(u-v)*ref/2
    if mode=='filtered' and sigma:
        y=[s*cmath.exp(1j*noise.gauss(0,sigma)) for s in y]
    mag=[abs(dot(y,f)) for f in templates(J)]
    if truth is not None: return mag[truth]
    return next(i for i,x in enumerate(mag) if x>=(1-1e-10)*max(mag))
def sim(labels,seed,cut=0):
    rng=random.Random(seed)
    return [z[-1] for z in run([setup(l,phase=[rng.uniform(0,math.tau) for i in range(3)],cut=cut) for l in labels])]
def score(data,labs,D,J,**kw):
    rng=random.Random(9085)
    return sum(detector(u,tuple(D),tuple(J),noise=rng,**kw)==sum(l)%48 for u,l in zip(data,labs))
def sample(values,n,seed):
    rng=random.Random(seed)
    return rng.sample([l for l in product(values,repeat=3) if -23<=sum(l)<=23],n)
def grid(data,labs):
    return [[score(data,labs,range(d),J) for J in windows] for d in sizes]
sizes=(1,3,5,8,10,12,15,17,20,23)
windows=[range(2),range(4),range(8),range(16),range(48),[0,7,19,33],[0,7,12,19,23,31,33,44]]
low=sample(range(-3,4),96,8574)
data=sim(low,9477)
base=grid(data,low)
print(base,flush=True)
high=sample([v for v in range(-7,8) if abs(v)>=4],128,60729)
extreme=sample([v for v in range(-23,24) if abs(v)>=8],64,84131)
hdata=sim(high,26884)
xdata=sim(extreme,31856)
hgrid=grid(hdata,high)
xgrid=grid(xdata,extreme)
print(hgrid,xgrid,flush=True)
def controls(y,l):
    out={}
    for d,j in [(20,8),(23,8),(23,48)]:
        D,J=range(d),range(j)
        results={}
        out[f"{d}x{j}"]=results
        results['flat']=score(y,l,D,J,kind='flat')
        results['stride6']=score(y,l,D,range(0,48,6))
        results['stride6_plus_one']=score(y,l,D,(*range(0,48,6),1))
        for mode in ('row','pixel','filtered'):
            results[mode]=[score(y,l,D,J,sigma=s,mode=mode) for s in (.00001,.0001,.001,.01,.1)]
    return out
detail={}
for name,y,l in [('low',data,low),('high',hdata,high),('extreme',xdata,extreme)]:
    detail[name]=controls(y,l)
    print(name,detail[name],flush=True)
def leakage(d):
    w=weights(tuple(range(d)))
    f=[abs(dot(w,[ex(k*j/23) for j in range(d)])) for k in range(23)]
    return dict(unit=f[7],linear=max(f[k] for k in first),cubic=max(f[k] for k in third-first-{7}),other=max(f[k] for k in set(range(23))-third))
alias=templates(tuple(range(0,48,6)))
alias_error=max(abs(a-b) for x,y in zip(alias,alias[8:]) for a,b in zip(x,y))
assert alias_error<1e-12
assert all(abs(leakage(d)['unit']-1)<1e-8 for d in sizes)
assert base[-1][4]==96
assert all(score(y,l,range(23),range(48))==score(y,l,range(23),range(48),kind='flat') for y,l in [(data,low),(hdata,high),(xdata,extreme)])
selfref={}
for name,y,l in [('low',data,low),('high',hdata,high),('extreme',xdata,extreme)]:
    selfref[name]={}
    for d,j in [(17,8),(20,8),(23,4),(23,8),(23,48)]:
        D,J=range(d),range(j)
        basepair=score(y,l,D,J,local=True)
        assert basepair==score(y,l,D,J,mode="pair",local=True)
        selfref[name][f"{d}x{j}"]=[basepair]+[score(y,l,D,J,mode="pixel",sigma=s,local=True) for s in (.0001,.001)]
    print(name,selfref[name],flush=True)
cut=sim(high[:32],26884,cut=5)
cut_ratios={}
for local in (False,True):
    ratios=[]
    for l,u,v in zip(high,hdata,cut):
        opts=dict(D=tuple(range(23)),J=tuple(range(48)),local=local,truth=sum(l)%48)
        ratios.append(detector(v,**opts)/detector(u,**opts))
    cut_ratios[str(local)]=sorted(ratios)
    print(local,sorted(ratios)[16],sum(r<.1 for r in ratios),flush=True)
pool=[l for l in product([v for v in range(-12,13) if abs(v)>=4],repeat=3)
      if abs(sum(l))<=23 and l not in set(high+extreme)]
fresh=random.Random(864011).sample(pool,128)
fdata=sim(fresh,671981)
validation={}
for d,j in [(12,8),(17,8),(20,8),(20,4),(23,48)]:
    D,J=range(d),range(j)
    scores=[score(fdata,fresh,D,J),score(fdata,fresh,D,J,local=True,mode="pair")]
    scores += [score(fdata,fresh,D,J,mode="pixel",sigma=s,local=True) for s in (.0001,.001,.01)]
    validation[f"{d}x{j}"]=scores
print(validation,flush=True)
result=dict(fresh=fresh,validation=validation,selfref=selfref,cut=cut_ratios,low=base,high=hgrid,extreme=xgrid,apertures=sizes,internal=list(map(list,windows)),leakage=[leakage(d) for d in sizes],
            samples=dict(low=low,high=high,extreme=extreme),alias_error=alias_error,sigma=[.00001,.0001,.001,.01,.1],details=detail)
Path(__file__).with_name("results.json").write_text(json.dumps(result,indent=2)+'\n')
