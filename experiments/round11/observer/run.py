"""Finite-time local linear response in the p-period graph equation."""
import os,json,math,random,subprocess,tempfile,statistics
from pathlib import Path
src=r"""
#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;
using V=vector<double>;
const double PI=acos(-1);
const int M=256, S=M+5, C=S/2, T=96;
V moments(int p){
    int len=S*S*p;
    V a(len),b(len),m(M);
    b[(C*S+C)*p]=1;
    m[0]=1;
    for(int n=1;n<M/2;n++){
        double f=n==1?.25:.5;
        double sum=0;
        for(int i=-n;i<=n;i++)for(int j=abs(i)-n;j<=n-abs(i);j+=2){
            int k=((i+C)*S+C+j)*p;
            int h=(i%p+p)%p;
            for(int z=0;z<p;z++){
                int t=k+z;
                double v=f*(b[t+S*p]+b[t-S*p]+b[k+p+(z+h)%p]+b[k-p+(z+p-h)%p])-a[t];
                a[t]=v;sum+=v*v;
            }
        }
        m[2*n]=2*sum-1;
        swap(a,b);
    }
    return m;
}
int main(){
    cout<<setprecision(17);
    for(int p:{1,10,11,12,13,14,15,16}){
        V m=moments(p);
        for(int N:{32,64,128,192,256}){
            V r(T+1);
            for(int i=0;i<N;i++){
                double u=(i+.5)*PI/N, wt=1;
                for(int n=2;n<N;n+=2)wt+=2*m[n]*cos(u*n);
                wt/=N*N;
                for(int j=0;j<N;j++){
                    double lambda=6-4*cos(u)-2*cos((j+.5)*PI/N);
                    double c=cos(.125*sqrt(lambda*(lambda+2)));
                    double y=wt,x=c*wt;
                    r[0]+=y;r[1]+=x;
                    for(int t=2;t<=T;t++){
                        double z=2*c*x-y;r[t]+=z;y=x;x=z;
                    }
                }
            }
            cout<<p<<" "<<N;for(double v:r)cout<<" "<<v;cout<<"\n";
        }
    }
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'signal'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',str(exe)],input=src,text=True,check=True)
    lines=subprocess.check_output([exe],text=True).splitlines()
rs={}
for line in lines:
    p,n,*s=line.split();rs.setdefault(int(n),{})[int(p)]=list(map(float,s))
diff={n:max(abs(a-b) for p in v for a,b in zip(v[p],rs[256][p])) for n,v in rs.items()}
print(diff)
for p in rs[256]:
    print(p,max(abs(a-b) for a,b in zip(rs[256][p],rs[256][12])))
assert diff[128]<1e-11 and diff[192]<1e-11
assert all(abs(s[0]-1)<1e-12 for s in rs[256].values())
labels=list(range(10,17))
# Neutral response is separable on the cubic lattice. Direct product integration for a check.
def neutral(t,N=40):
    a=[2-2*math.cos(math.pi*(j+.5)/N) for j in range(N)]
    return math.fsum(math.cos(t*math.sqrt(v*(v+2))) for x in a for y in a for z in a for v in [x+y+z])/N**3
neutral_err=max(abs(neutral(t,64)-rs[256][1][8*t]) for t in (1,6,12))
assert neutral_err<1e-11
print('neutral error',neutral_err)
seed=513318
rng=random.Random(seed)
n=1000
sigma=(.001,.003,.01,.03,.05)
out=[]
def dot(a,b):return math.fsum(map(float.__mul__,a,b))
for T in (4,8,12):
    templates=[rs[128][p][1:T*8+1] for p in labels]
    probes=[rs[256][p][1:T*8+1] for p in labels]
    norm=[dot(t,t)/2 for t in templates]
    def score(v):return [dot(v,t)-q for t,q in zip(templates,norm)]
    nearest=min((math.dist(u,v),labels[i],labels[j]) for i,u in enumerate(probes) for j,v in enumerate(probes) if i<j)
    print('nearest',T,nearest)
    c=[[[0]*7 for _ in labels] for _ in sigma]
    for true,v in enumerate(probes):
        signal=score(v)
        for rep in range(n):
            xi=[rng.gauss(0,1) for j in range(T*8)]
            inner=[sum(map(float.__mul__,xi,t)) for t in templates]
            for a,s in enumerate(sigma):
                z=[x+s*y for x,y in zip(signal,inner)]
                c[a][true][z.index(max(z))]+=1
    for s,cm in zip(sigma,c):
        hits=sum(r[j] for j,r in enumerate(cm))
        out.append(dict(time=T,sigma=s,trials=n*7,hits=hits,correct=hits/(7*n),confusion=cm,min_pair=nearest))
        print(T,s,hits/(7*n))
# Balanced negative control. Reuse a noisy signal once per possible truth label.
ctrl=[]
for s in sigma:
    neutral_signal=rs[256][1][1:]
    assigned=[0]*7
    for rep in range(n):
        obs=[v+rng.gauss(0,s) for v in neutral_signal]
        z=score(obs);assigned[z.index(max(z))]+=1
    ctrl.append(dict(sigma=s,assigned_per_truth=assigned,hits=sum(assigned),trials=n*7))
data=dict(seed=seed,dt=.125,convergence=diff,neutral_check=neutral_err,returns=rs[256],classification=out,neutral_control=ctrl)
Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
