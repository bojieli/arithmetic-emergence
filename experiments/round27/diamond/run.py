"""Single-shot test, requires Python 3 and C++17. Run in any directory."""
from pathlib import Path
import subprocess,tempfile,json,random,math,cmath,os
cpp=r"""
#include <cmath>
#include <cstdio>
#include <vector>
#include <complex>
using namespace std;
using z=complex<double>;
int main(){
  int p,m,a,b,c,cut,end,period;
  double A,x,y,v,l0,l1,l2,l3;
  while(scanf("%d%d%d%d%d%d%d%d%lf%lf%lf%lf%lf%lf%lf%lf",&p,&m,&a,&b,&c,&cut,&end,&period,&A,&x,&y,&v,&l0,&l1,&l2,&l3)==16){
    int n=4*p;
    double dt=1./m,k=p*p/144.,w=sqrt(1.3),link[]={l0,l1,l2,l3};
    vector<z> u(n),old(n),f(n),basis(p);
    for(int j=0;j<p;j++)basis[j]=polar(1.,2*acos(-1.)*j/p);
    auto coeff=[&](vector<z>&g,int i,int r){
      z s=0.;
      for(int j=0;j<p;j++)s+=g[i*p+j]*conj(basis[j*(r+p)%p]);
      return s/double(p);};
    for(int j=0;j<p;j++){
      z X=A*((a?polar(1.,x)*basis[j*a%p]:z(0))+(b?polar(1.,y)*basis[j*b%p]:z(0))),Z=c?A*polar(1.,v)*basis[j*c%p]:z(0);
      u[j]=1.+X;u[j+p]=1.-X;u[j+2*p]=1.+Z;u[j+3*p]=1.-Z;
    }
    for(int t=0;t<=end;t++){
      if(t%period==0){
        printf("%d",t);
        for(int r:{7,10}){
          z val=.5*(coeff(u,2,r)-coeff(u,3,r));
          printf(" %.15g %.15g",val.real(),val.imag());
        }
        puts("");
      }
      for(int i=0;i<4;i++){
        int h=i<2?2:0;
        double q=link[i<2?2*i:i-2],r=link[i<2?2*i+1:i];
        for(int j=0;j<p;j++){
          int d=i*p+j;
          z s=u[d];
          f[d]=k*(u[d+(j==p-1?1-p:1)]+u[d+(j==0?p-1:-1)]-2.*s)
             +q*(u[h*p+j]-s)+r*(u[(h+1)*p+j]-s)
             -s*(1.3-.1*log(max(norm(s),1e-200)));
        }
        if(cut)for(int r:{cut,-cut}){
          z g=coeff(f,i,r);
          for(int j=0;j<p;j++)f[i*p+j]-=g*basis[j*(r+p)%p];
        }
      }
      if(!t)for(int i=0;i<n;i++)old[i]=u[i]*z(1,-dt*w)+f[i]*(.5*dt*dt);
      for(int i=0;i<n;i++)old[i]=2.*u[i]-old[i]+dt*dt*f[i];
      old.swap(u);
    }
  }
}"""
def case(b,A=.3,L=1.,phase=(0.,0.,0.),p=48,m=32,block=False,end=16,period=8,a=1,c=4):
    return (p,m,a,b,c,(a+b if block else 0),round(end*m),period,A,*phase,*([L]*4 if isinstance(L,(float,int)) else L))
def simulate(jobs):
    data=''.join(' '.join(map(str,q))+'\n' for q in jobs)
    it=iter(subprocess.check_output([exe],input=data,text=True).splitlines())
    out=[]
    for q in jobs:
        rows={}
        for _ in range(q[6]//q[7]+1):
            t,x,y,z,w=map(float,next(it).split())
            rows[t/q[1]]=(complex(x,y),complex(z,w))
        out.append(rows)
    assert next(it,None) is None
    return out
tmp=tempfile.TemporaryDirectory()
exe=Path(tmp.name)/'solver'
subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++17","-x","c++","-","-o",exe],input=cpp,text=True,check=True)
def summary(x):
    y=sorted(x)
    return dict(min=y[0],p05=y[round(.05*(len(y)-1))],median=y[len(y)//2],p95=y[round(.95*(len(y)-1))],max=y[-1])
def organized(data,t):
    return [abs(d[t][i//2]) for i,d in enumerate(data)], [abs(data[0][t][1]),abs(data[2][t][0])]
def four(A,L,t,p=48,m=32,phase=(0.,0.,0.)):
    jobs=[case(b,A,L,phase,p=p,m=m,block=u,end=t,period=round(t*m)) for b in (2,5) for u in (False,True)]
    vals,cross=organized(simulate(jobs),t)
    return dict(p=p,m=m,t=t,A=A,L=L,targets=vals[::2],blocks=vals[1::2],others=cross)
search=[]
for A in (.15,.25,.35,.45):
 for L in (.1,.25,.5,1.,2.,4.):
    data=simulate([case(b,A,L,block=u,end=32) for b in (2,5) for u in (False,True)])
    candidates=[]
    for t in data[0]:
        vals,cross=organized(data,t)
        signal=min(vals[::2])
        leakage=max(*cross,*vals[1::2])
        if leakage<.1*signal:candidates.append((signal,t,leakage))
    if candidates:
        signal,t,leakage=max(candidates)
        search.append(dict(A=A,L=L,t=t,minimum=signal,leakage=leakage))
best=max(search,key=lambda q:q['minimum'])
A,L,t=best['A'],best['L'],best['t']
threshold=best['minimum']/2
print(best,flush=True)
resolution=[four(A,L,t,p,m) for p,m in [(48,32),(48,64),(48,128),(192,128),(192,256)]]
timing=[four(A,L,t+d) for d in (-2,-1,-.5,-.25,.25,.5,1,2)]
# All four rows are multiplied by common spatial contrast or perturbed separately.
rng=random.Random(8937)
def test(disorder,jitter,common=False,n=256):
    jobs=[]

    for i in range(n):
        b=2 if i%2==0 else 5
        phase=[rng.uniform(-math.pi,math.pi) for _ in range(3)]
        pert=[L*(1+rng.uniform(-disorder,disorder)) for _ in range(4)]
        if common:pert=[pert[0]]*4
        end=round(32*(t+rng.uniform(-jitter,jitter)))
        for u in [False,True]:
            jobs.append(case(b,A,pert,phase,block=u,end=end/32,period=end))
    runs=simulate(jobs)
    reads=[list(d.values())[-1] for d in runs]
    def collect(y):
        return [abs(v[i%2]) for i,v in enumerate(y)]
    signal,blocked=map(collect,(reads[::2],reads[1::2]))
    other=[abs(v[1-i%2]) for i,v in enumerate(reads[::2])]
    ratios=[b/s for b,s in zip(blocked,signal)]
    scores=[]
    for sigma in (0.,.0005,.001,.002,.005):
        good=accepted=false=0
        repetitions=1 if not sigma else 50
        for _ in range(repetitions):
            for i,(u,v) in enumerate(zip(reads[::2],reads[1::2])):
                def decide(z):
                    y=[abs(c+sigma/math.sqrt(96)*complex(rng.gauss(0,1),rng.gauss(0,1))) for c in z]
                    return -1 if max(y)<threshold else int(y[1]>y[0])
                pred=decide(u)
                good+=pred==i%2
                accepted+=pred>=0
                false+=decide(v)>=0
        scores.append(dict(site_sigma=sigma,correct=good/(n*repetitions),accepted=accepted/(n*repetitions),accepted_after_block=false/(n*repetitions)))
    out=dict(n=n,disorder=disorder,jitter=jitter,common=common,target=summary(signal),blocked=summary(blocked),other=summary(other),ratio=summary(ratios),
             tenfold=sum(r<.1 for r in ratios)/n,scores=scores)
    print(disorder,jitter,common,out['tenfold'],out['target']['median'],out['ratio']['median'],[(round(s['correct'],3),round(s['accepted_after_block'],3)) for s in scores],flush=True)
    return out
tests=[test(d,j,s) for d,j,s in [(0,0,False),(0,.5,False),(0,2,False),(.001,.5,False),(.01,.5,False),(.05,.5,False),(.2,.5,False),(.05,.5,True),(.2,.5,True)]]
controls=[]
for b in (2,5):
    target=int(b==5)
    jobs=[case(b,A,L,end=t,period=round(t*32),a=0),case(0,A,L,end=t,period=round(t*32)),case(b,A,L,end=t,period=round(t*32),c=0)]
    job=list(case(b,A,L,end=t,period=round(t*32)))
    job[5]=6 if b==2 else 3
    jobs.append(tuple(job))
    signals=[abs(d[t][target]) for d in simulate(jobs)]
    controls.append(dict(b=b,missing=signals[:3],wrong_block=signals[3]))
print(controls)
assert tests[0]['tenfold']==1 and tests[2]['tenfold']==1
assert all(max(r['blocks'])<.1*min(r['targets']) or all(x<.1*y for x,y in zip(r['blocks'],r['targets'])) for r in resolution)
assert tests[6]['tenfold']<tests[8]['tenfold']
artifact=dict(controls=controls,seed=8937,search=search,best=best,threshold=threshold,resolution=resolution,timing=timing,tests=tests)
Path(__file__).with_name('results.json').write_text(json.dumps(artifact,indent=2)+'\n')
