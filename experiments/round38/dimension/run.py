from pathlib import Path
from collections import Counter
from math import log,log2,sqrt,dist,fsum,erf
import subprocess,tempfile,os,random,json
src=r"""
#include <iostream>
#include <cmath>
#include <vector>
#include <array>
#include <iomanip>
#include <algorithm>
#include <random>
using namespace std;
int main(){
    cout<<setprecision(17);
    int m,p,q,T,shuffle;double A;
    while(cin>>m>>p>>q>>T>>A>>shuffle){
        int N=m*m*p*q;
        vector<array<int,6>> g(N);
        vector<int> perm(N);
        for(int i=0;i<N;i++)perm[i]=i;
        mt19937 rng(83625);
        if(shuffle)std::shuffle(perm.begin(),perm.end(),rng);
        auto ix=[&](int x,int y,int z,int w){
            return perm[(((x+m)%m*m+(y+m)%m)*p+(z+p+m*p)%p)*q+(w+q)%q];
        };
        for(int x=0;x<m;x++)for(int y=0;y<m;y++)for(int z=0;z<p;z++)for(int w=0;w<q;w++){
            auto &v=g[ix(x,y,z,w)];
            v={ix(x+1,y,z,w),ix(x-1,y,z,w),ix(x,y+1,z+x,w),ix(x,y-1,z-x,w),ix(x,y,z,w+1),ix(x,y,z,w-1)};
            if(shuffle)std::shuffle(v.begin(),v.end(),rng);
        }
        vector<double> u(N),b(N);int o=ix(0,0,0,0);
        u[o]=A;cout<<1.;
        for(int t=0;t<T;t++){
            for(int i=0;i<N;i++){
                auto const &v=g[i];double a=u[i];
                double s=0;for(int j:v)s+=u[j];
                b[i]=2*a-b[i]+.04*(s-7*a+(a!=0?.1*a*log(a*a):0));
            }
            swap(u,b);cout<<" "<<u[o]/A;
        }
        cout<<"\n";
    }
}
"""
def base(m,p):
    seen={(0,0,0)}
    frontier=seen.copy()
    S=[1]
    while frontier:
        nxt=set()
        for x,y,z in frontier:
            for j in [-1,1]:
                nxt.add(((x+j)%m,y,z))
                nxt.add((x,(y+j)%m,(z+j*x)%p))
        frontier=nxt-seen;seen.update(frontier)
        if frontier:S.append(len(frontier))
    assert sum(S)==m*m*p
    return S
def volumes(m,p,q):
    S=base(m,p);V=[]
    for r in range(len(S)+q//2):
        V.append(sum(k*max(0,min(q,2*(r-i)+1)) for i,k in enumerate(S)))
    assert V[-1]==m*m*p*q
    return V
small=volumes(10,5,9)
print('small',small,[(r,log2(small[min(2*r,len(small)-1)]/small[r])) for r in [1,2,4,8,16] if r<len(small)])
large=[]
for m in [20,40,80,160,320]:
    for q in [9,m-1]:
        v=volumes(m,5,q)
        r=m//5
        large.append(dict(m=m,q=q,r=r,volume=v[r],double=v[2*r],dim=log2(v[2*r]/v[r])))
print('large',large)
amplitudes=[.01,.1,1.,10.]
qvals=[5,7,9,11,13,17,25,65]
grids=[(m,p,q) for m in (5,10,15) for p in (1,5) for q in qvals]
truth=(10,5,9)
T=96
tasks=[(m,p,q,T,a,0) for m,p,q in grids for a in amplitudes]+[(10,5,9,T,a,1) for a in amplitudes]
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'wave'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-x','c++','-','-o',exe],input=src,text=True,check=True)
    records=subprocess.check_output([exe],text=True,input=''.join(' '.join(map(str,row))+'\n' for row in tasks)).splitlines()
signals={((m,p,q),a,j):list(map(float,s.split())) for (m,p,q,_,a,j),s in zip(tasks,records,strict=True)}
assert max(dist(signals[truth,a,1],signals[truth,a,0]) for a in amplitudes)<1e-10
for a in amplitudes:
    v=signals[truth,a,0];w=signals[(10,5,65),a,0]
    assert max(abs(x-y) for x,y in zip(v[:9],w[:9]))<1e-13
    assert abs((v[9]-w[9])-2*.04**9)<1e-15
def model(g):
    V=volumes(*g)
    return dict(graph=g,V=V,d4=log2(V[min(8,len(V)-1)]/V[4]))
models=[model(g) for g in grids]
i0=grids.index(truth)
rng=random.Random(58341)
rows=[]
for a in amplitudes:
    for end in [16,32,48,64,80]:
        for taken in (a,1.) if a!=1 and end==80 else (a,):
            sig=signals[truth,a,1]
            opt=[signals[g,taken,0][1:end+1] for g in grids]
            closest=min((dist(v,sig[1:end+1]),g) for v,g in zip(opt,grids) if g!=truth)
            for noise in ([.001,.01] if taken==a else [.001]):
                reps=500
                hits=0;dhits=0;future=0.;err=0.
                choices=Counter()
                for k in range(reps):
                    sample=[x+rng.gauss(0,noise) for x in sig[1:end+1]]
                    idx=min(range(len(grids)),key=lambda i:dist(opt[i],sample))
                    choices[idx]+=1
                    if idx==i0:hits+=1
                    error=abs(models[idx]['d4']-models[i0]['d4'])
                    if error<.01:dhits+=1
                    err+=error/reps
                    future+=dist(signals[grids[idx],taken,0][81:],sig[81:])**2/(16*reps)
                row=dict(launch=a,fit=taken,end=end,noise=noise,nearest_alternative=closest,reps=reps,hits=hits,d4_hits=dhits,mae=err,held_rms=sqrt(future),counts=choices)
                rows.append(row)
                if a==1 or end==80:print(a,taken,end,noise,hits,dhits,err,sqrt(future),closest,flush=True)
blind=[]
keys=[(g,a) for g in grids for a in amplitudes]
templates=[signals[g,a,0][1:81] for g,a in keys]
for a in amplitudes:
    u=signals[truth,a,1]
    assert abs(u[1]-1.72-.008*log(a))<1e-14
    for sigma in (.001,.01):
        successes=0;amphits=0
        for rep in range(500):
            samples=[x+rng.gauss(0,sigma) for x in u[1:81]]
            g,pick=keys[min(range(len(keys)),key=lambda j:dist(templates[j],samples))]
            successes+=g==truth
            amphits+=pick==a
        print("blind",a,sigma,successes,amphits)
        blind.append(dict(amplitude=a,noise=sigma,graph=successes,amplitude_hits=amphits,n=500))
def independent():
    pos={(0,0,0,0)};front=pos.copy()
    counts=[1]
    for n in range(14):
        nxt=set()
        for x,y,z,w in front:
            for j in [-1,1]:
                nxt.update([((x+j)%10,y,z,w),(x,(y+j)%10,(z+x*j)%5,w),(x,y,z,(w+j)%9)])
        front=nxt-pos;pos.update(front);counts.append(len(pos))
    return counts
assert independent()==small
Path(__file__).with_name('results.json').write_text(json.dumps(dict(blind=blind,small=small,large=large,models=models,rows=rows,traces={str(k):v for k,v in signals.items()}),indent=1)+'\n')
