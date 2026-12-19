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
                fill(out.begin(),out.end(),Z{});
                for(int d=0;d<M;d++){
                    Z q=conj(e[t*d%M])/(2.*N);
                    for(int j=0;j<P;j++)out[j]+=q*(u[2*N+d*P+j]-u[3*N+d*P+j]);
                }
                for(int l=0;l<P;l++){
                    Z w=0.;
                    for(int j=0;j<P;j++)w+=out[j]*conj(r[l*j%P]);
                    printf(" %.12g %.12g",w.real(),w.imag());
                }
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
def setup(labels,A=.3,T=8,cut=0,g=.5,h=.25,bias=0.,P=48,m=16,phase=(0,0,0),tags=(1,4,2),M=23,period=None):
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
def assess(v,labels):
    q=sum(labels)%len(v)
    return abs(v[q]),max(abs(z) for j,z in enumerate(v) if j!=q)
def selection(order,tags=(1,4,2),M=23,parity=True):
    return [q for q in product(range(-order,order+1),repeat=3) if sum(map(abs,q))<=order and
            (not parity or ((q[0]+q[1])%2==0 and q[2]%2)) and
            sum((d-1)*k for d,k in zip(q,tags))%M==0]
rules=dict(fifth=selection(5),seventh=selection(7),broken=selection(3,parity=False),equal=selection(3,(1,1,2)))
assert rules['fifth']==[(1,1,1)]
print(rules,flush=True)
seed=34710
rng=random.Random(seed)
A=.45
T=16
def stats(values):
    v=sorted(values)
    return dict(min=v[0],p05=v[int(.05*len(v))],median=v[len(v)//2],p95=v[int(.95*len(v))],max=v[-1])
def decode(v):
    return max(range(len(v)),key=lambda i:abs(v[i]))
def trial(labels,phases,cut=True,**kw):
    exclude=sum(kw.get("tags",(1,4,2))[:2])
    jobs=[setup(l,A=A,T=T,phase=p,**kw) for l,p in zip(labels,phases)]
    waves=[r[-1] for r in run(jobs)]
    metrics=[assess(v,l) for v,l in zip(waves,labels)]
    report=dict(n=len(labels),amplitude=stats([s for s,f in metrics]),ratio=stats([f/s for s,f in metrics]),
                correct=sum(decode(v)==sum(l)%len(v) for l,v in zip(labels,waves)))
    if cut:
        blocked=[r[-1] for r in run([setup(l,A=A,T=T,phase=p,cut=exclude,**kw) for l,p in zip(labels,phases)])]
        fraction=[assess(v,l)[0]/s for v,l,(s,f) in zip(blocked,labels,metrics)]
        report.update(blocked_ratio=stats(fraction),tenfold=sum(f<.1 for f in fraction),blocked_readable=sum(decode(v)==sum(l)%len(v) for l,v in zip(labels,blocked)))
    else: blocked=[]
    print(kw,report,flush=True)
    return report,waves,blocked
def randomphase(n):return [tuple(rng.uniform(-math.pi,math.pi) for _ in range(3)) for _ in range(n)]
grid=list(product(range(-3,4),repeat=3))
ph=randomphase(len(grid))
baseline,waves,blocked=trial(grid,ph)
def noisy(sigma,reps=10):
    # exact independent noise in the Fourier readout
    local=random.Random(238404)
    correct=accepted=false=0
    threshold=5*sigma/math.sqrt(2*23*48)
    for l,u,v in zip(grid,waves,blocked):
        for _ in range(reps):
            def choose(x):
                out=[abs(a+sigma/math.sqrt(2*23*48)*complex(local.gauss(0,1),local.gauss(0,1))) for a in x]
                return out.index(max(out)) if max(out)>threshold else None
            d=choose(u)
            correct+=d==sum(l)%48
            accepted+=d!=None
            false+=choose(v)!=None
    return dict(site_sigma=sigma,threshold=threshold,repeats=reps,correct=correct/(len(grid)*reps),accepted=accepted/(len(grid)*reps),accepted_blocked=false/(len(grid)*reps))
noise=[noisy(s) for s in (.00025,.0005,.001,.002,.005)]
print(noise,flush=True)
wide=[tuple(rng.randrange(-24,24) for _ in range(3)) for _ in range(80)]
wideph=randomphase(len(wide))
broad=trial(wide,wideph)[0]
rules["long"]=selection(7,(1,10,3),47)
assert rules["long"]==[(1,1,1)]
long=trial(wide,wideph,tags=(1,10,3),M=47)[0]
assert baseline["correct"]==343 and baseline["tenfold"]>335
sample=grid[::10]
testph=ph[::10]
controls={}
for name,opts in [('reference',{}),('one_edge',dict(bias=.1)),('equal_tags',dict(tags=(1,1,2),cut=False)),
                  ('zero_tags',dict(tags=(0,0,0),cut=False)),('double_time_steps',dict(m=32,cut=False)),
                  ('no_spatial_hop',dict(h=0.,cut=False))]:
    controls[name]=trial(sample,testph,**opts)[0]
finer=trial(sample[::5],testph[::5],P=192,m=64)[0]
wrong=[r[-1] for r in run([setup(l,A=A,T=T,phase=p,cut=6) for l,p in zip(sample,testph)])]
wrong_ratio=stats([assess(u,l)[0]/assess(v,l)[0] for u,l,v in zip(wrong,sample,waves[::10])])
results=dict(long=long,seed=seed,rules=rules,grid=baseline,noise=noise,wide=broad,controls=controls,finer=finer,wrong_ratio=wrong_ratio)
Path(__file__).with_name("results.json").write_text(json.dumps(results,indent=2)+'\n')
