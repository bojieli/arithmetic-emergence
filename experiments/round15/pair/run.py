"""Neutral pair on an infinite lattice. Full relative-coordinate band via residual checks."""
from pathlib import Path
from math import pi,sin,cos,sqrt
import subprocess, tempfile, json, os, cmath, random
src=r"""
#include <cmath>
#include <iostream>
#include <vector>
#include <iomanip>
using namespace std;
void solve(int L,double U,int sector,double a,double b,double c){
    double pi=acos(-1.),B=2*pi*sector/12;
    int n=2*L+1,M=n*n*n,mid=M/2;
    double k[3]={pi*a,pi*b,pi*c};
    struct edge{int i,j,d;double t,s;};
    vector<edge> edges;
    vector<double> outside(M),f(M),z(M);
    f[mid]=1;
    for(int x=-L;x<=L;x++)for(int y=-L;y<=L;y++)for(int w=-L;w<=L;w++){
        int i=mid+x*n*n+y*n+w;
        int r[3]={x,y,w},inc[3]={n*n,n,1};
        double q[3]={k[0]-B*y,k[1]+B*x,k[2]};
        for(int d=0;d<3;d++){
            double t=2*cos(q[d]/2);
            if(r[d]<L)edges.push_back({i,i+inc[d],d,t,sin(q[d]/2)});
            if(abs(r[d])==L)outside[i]+=t*t;
        }
    }
    int iter=0;
    for(;iter<400;iter++){
        fill(z.begin(),z.end(),0.);
        z[mid]=U*f[mid];
        for(auto &e:edges){z[e.i]+=e.t*f[e.j];z[e.j]+=e.t*f[e.i];}
        double m=0,s=0;
        for(int i=0;i<M;i++){m+=z[i]*f[i];s+=z[i]*z[i];}
        double r=0;
        for(int i=0;i<M;i++)r+=(z[i]-m*f[i])*(z[i]-m*f[i]);
        if(r<1e-21){
            double ext=0,v[3]={};
            for(int i=0;i<M;i++)ext+=outside[i]*f[i]*f[i];
            for(auto &e:edges)v[e.d]+=2*e.s*f[e.i]*f[e.j];
            cout<<L<<" "<<U<<" "<<sector<<" "<<a<<" "<<b<<" "<<c<<" "<<-m<<" "<<v[0]<<" "<<v[1]<<" "<<v[2]<<" "<<f[mid]*f[mid]<<" "<<sqrt(r)<<" "<<sqrt(ext)<<" "<<iter<<"\n";
            return;
        }
        for(int i=0;i<M;i++)f[i]=z[i]/sqrt(s);
    }
    throw 1;
}
int main(){
    cout<<setprecision(16);
    for(double U:{16.,32.,64.,128.})for(int L:{6,10}){
        solve(L,U,1,0,0,0);
        for(double a:{.25,.5,.75,1.}){
            solve(L,U,1,a,0,0);
            solve(L,U,1,0,a,0);
            solve(L,U,1,0,0,a);
        }
        solve(L,U,1,.25,.5,.75);
        solve(L,U,1,1,1,1);
    }
    for(int s:{0,2,3,4,5,6}){
        solve(10,16,s,0,0,0);
        solve(10,16,s,.5,0,0);
        solve(10,16,s,0,0,.5);
    }
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'pair'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True).splitlines()
fields='L U sector a b c energy vx vy vw onsite inner_residual outer_residual iterations'.split()
rows=[dict(zip(fields,map(float,x.split()))) for x in raw]
for row in rows:
    U=row['U'];k=[pi*row[i] for i in 'abc']
    row['energy2']=-U-4/U*sum(1+cos(q) for q in k)
    x,y,w=[2*(1+cos(q)) for q in k]
    B=pi*row['sector']/6
    flux=(cos(B)-1)*(8*(x*cos(k[1])+y*cos(k[0]))+4*x*y)
    C4=-2*(x*x+y*y+w*w)+8*(x*y+x*w+y*w)+flux
    row['energy4']=row['energy2']-C4/U**3
    row['velocity2']=[4/U*sin(q) for q in k]
    gap=-row['energy']-12
    assert gap>0
    r2=row['inner_residual']**2+row['outer_residual']**2
    row['energy_residual_bound']=r2/gap
    row['velocity_residual_bound']=4*sqrt(r2)/gap
def get(U,a,b,c,L=10,sector=1):
    return next(e for e in rows if [e[k] for k in ['U','a','b','c','L','sector']]==[U,a,b,c,L,sector])
for U in [16,32,64,128]:
    origin=get(U,0,0,0);x=get(U,.5,0,0);y=get(U,0,.5,0);w=get(U,0,0,.5)
    assert abs(x['energy']-y['energy'])<1e-11 and abs(x['vx']-y['vy'])<1e-11
    print(U,origin['energy'],origin['onsite'],x['vx'],y['vy'],w['vw'],x['vx']/w['vw'],w['energy']-x['energy'],max(abs(e['energy']-e['energy2']) for e in rows if e['U']==U and e['sector']==1 and e['L']==10))
print('bounds',max(e['energy_residual_bound'] for e in rows if e['L']==10),max(e['velocity_residual_bound'] for e in rows if e['L']==10))
print('radius',max(abs(e['energy']-get(e['U'],e['a'],e['b'],e['c'])['energy']) for e in rows if e['L']==6))
print('other',[(s,get(16,.5,0,0,sector=s)['vx'],get(16,0,0,.5,sector=s)['vw']) for s in range(7)])
assert len(rows)==138
assert max(e['velocity_residual_bound'] for e in rows if e['L']==10)<2e-7
for U in [16,32,64,128]:
    anis=get(U,0,0,.5)['vw']-get(U,.5,0,0)['vx']
    print('4th',U,anis*U**3,80*(1-cos(pi/6)),max(abs(e['energy']-e['energy4']) for e in rows if e['U']==U and e['sector']==1 and e['L']==10))
# Direct action of two independent hopping operators before gauge reduction
rng=random.Random(875)
def shift(a,j,t):
    return tuple(v+t*(i==j) for i,v in enumerate(a))
def diff(a,b):
    return tuple(x-y for x,y in zip(a,b))
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
worst=0.
for _ in range(1000):
    B=pi*rng.randint(0,6)/6
    K=[rng.uniform(-pi,pi) for i in range(3)]
    a,b=[tuple(rng.randint(-3,3) for i in range(3)) for j in range(2)]
    r=diff(a,b)
    vals={shift(r,j,t):complex(rng.random(),rng.random()) for j in range(3) for t in [-1,1]}
    def phase(x,y):
        d=diff(x,y)
        return cmath.exp(1j*(dot(K,y)-B*y[0]*d[1]+(dot(K,d)-B*d[0]*d[1])/2))
    def wave(x,y):
        return phase(x,y)*vals[diff(x,y)]
    raw=0j;reduced=0j
    for j in range(3):
        t_j=2*cos((K[j]+[-B*r[1],B*r[0],0][j])/2)
        for t in [-1,1]:
            raw+=cmath.exp(1j*B*a[0]*t*(j==1))*wave(shift(a,j,t),b)
            raw+=cmath.exp(-1j*B*b[0]*t*(j==1))*wave(a,shift(b,j,t))
            reduced+=t_j*vals[shift(r,j,t)]
    worst=max(worst,abs(raw-phase(a,b)*reduced))
print('gauge check',worst)
assert worst<1e-12
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
