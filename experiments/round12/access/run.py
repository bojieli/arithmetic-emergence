"""Partial internal preparation and unknown gain in the p-period graph equation."""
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
vector<V> moments(int p){
    int len=S*S*p;
    V a(len),b(len);vector<V> m(5,V(M));
    b[(C*S+C)*p]=1;
    for(auto &v:m)v[0]=1;
    for(int n=1;n<M/2;n++){
        double f=n==1?.25:.5;
        
        for(int i=-n;i<=n;i++)for(int j=abs(i)-n;j<=n-abs(i);j+=2){
            int k=((i+C)*S+C+j)*p;
            int h=(i%p+p)%p;
            for(int z=0;z<p;z++){
                int t=k+z;
                double v=f*(b[t+S*p]+b[t-S*p]+b[k+p+(z+h)%p]+b[k-p+(z+p-h)%p])-a[t];
                a[t]=v;
            }
        }
        
        int center=(C*S+C)*p;
        for(int j=0;j<(p==1?1:5);j++){
            for(int z=-j;z<=j;z++)m[j][n]+=a[center+(p+z)%p];
        }
        swap(a,b);
    }
    return m;
}
int main(){
    cout<<setprecision(17);
    for(int p:{1,10,11,12,13,14,15,16}){
        auto moments0=moments(p);for(int jwidth=0;jwidth<(p==1?1:5);jwidth++){auto &m=moments0[jwidth];
        for(int N:{96,128}){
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
            cout<<N<<" "<<p<<" "<<1+2*jwidth;for(double v:r)cout<<" "<<v;cout<<"\n";
        }
    }}
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'signal'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',str(exe)],input=src,text=True,check=True)
    lines=subprocess.check_output([exe],text=True).splitlines()
coarse={};returns={}
for l in lines:
    n0,p,m,*r=l.split()
    (coarse if int(n0)==96 else returns)[int(p),int(m)]=list(map(float,r))
delta=max(abs(a-b) for k in returns for a,b in zip(returns[k],coarse[k]))
print('max difference',delta)
assert delta<1e-9
mvals=[1,3,5,7,9]
pvals=list(range(10,17))
def dot(a,b):return sum(map(float.__mul__,a,b))
def norm(v):return math.sqrt(dot(v,v))
def scale(v,s):return [x*s for x in v]
def subtract(v,w):return [x-y for x,y in zip(v,w)]
neutral=returns[1,1][1:]
u=scale(neutral,1/norm(neutral))
keys=[(p,m) for p in pvals for m in mvals]
signal=[];directions=[]
for key in keys:
    r=returns[key]
    assert abs(r[0]-1)<1e-12
    y=r[1:]
    signal.append(y)
    proj=subtract(y,scale(u,dot(y,u)))
    directions.append(scale(proj,1/norm(proj)))
sims=[[dot(d,t) for d in directions] for t in signal]
assert max(abs(dot(d,neutral)) for d in directions)<1e-12
seed=982157
rng=random.Random(seed)
sigma=.01
n=1000
purities=[1,.5,.25,.1,0]
rows=[];equal_energy={}
for m in mvals:
    stats_energy=0
    ix=[keys.index((p,m)) for p in pvals]
    stats=[[0]*4 for _ in purities]
    for i in range(n):
        noise=[rng.gauss(0,sigma) for _ in u]
        scores=[dot(noise,d) for d in directions]
        g=rng.uniform(.7,1.3)
        for j in ix:
            z=[s+g*r/math.sqrt(m) for s,r in zip(scores,sims[j])]
            idx=z.index(max(z)) if max(z)>0 else 0
            stats_energy+=keys[idx][0]==keys[j][0]
            for a,counts in zip(purities,stats):
                q=g*a
                y=[s+q*r for s,r in zip(scores,sims[j])]
                best=y.index(max(y))
                if y[best]<=0:best=0
                known=max(ix,key=y.__getitem__)
                if y[known]<=0:known=ix[0]
                counts[0]+=keys[best][0]==keys[j][0]
                counts[1]+=keys[known][0]==keys[j][0]
                counts[2]+=best==j
                counts[3]+=keys[best][1]==m
    print("equal energy",m,stats_energy/(7*n))
    equal_energy[m]=stats_energy
    for a,counts in zip(purities,stats):
        if a==0:assert counts[0]==counts[1]==n
        row=dict(width=m,contrast=a,n=n*7,blind_period=counts[0],known_width_period=counts[1],joint=counts[2],width_only=counts[3])
        rows.append(row)
        print(m,a,[round(h/(7*n),4) for h in counts])
results=dict(convergence=delta,equal_energy_hits=equal_energy,seed=seed,sigma=sigma,rows=rows,returns={f'{p},{m}':v for (p,m),v in returns.items()})
Path(__file__).with_name('results.json').write_text(json.dumps(results,indent=2)+'\n')
