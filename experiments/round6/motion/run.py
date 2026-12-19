"""Directly compile and run in a temporary directory with standard C++17."""
import subprocess,os,json,tempfile
from pathlib import Path
source=r'''
#include <array>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <vector>
#include <algorithm>
#include <cassert>
using namespace std;
using Vec=vector<double>;
int n,N;
vector<array<int,4>> g;
int pos(int x,int y=0,int z=0){return ((x+n)%n*n+(y+n)%n)*n+(z+n)%n;}
double force(double x){
 double r=abs(x),b=1.474;
 if(r<=.31)return 0;
 double f=(r<.42)?(r-.31)/.11*(6*.42+b/2):6*r+b/2+clamp((r-.58)/.26,0.,1.)*b/2;
 return copysign(f,x);
}
struct State{
 Vec a,b,c;
 State():a(N),b(N),c(N){}
 void seed(int x,int dir,double kick,double scale=1){
   a[pos(x)]+=scale*.5455;b[pos(x)]+=scale*.5455;
   b[pos(x+dir)]+=scale*kick;b[pos(x-dir)]-=scale*kick;
 }
 void step(bool free=false){
   for(int i=0;i<N;i++){
    auto [p,q,r,s]=g[i];
    c[i]=b[i]+.25*(b[p]+b[q]+b[r]+b[s]-(free?0:force(b[i])))-a[i];
   }
   a.swap(b);b.swap(c);
 }
};
void single(double kick,int mode){
 State f;
 f.seed(0,1,kick);
 for(int t=1;t<=128;t++){
   if(mode==2){
     fill(f.a.begin(),f.a.end(),0);fill(f.b.begin(),f.b.end(),0);
     f.a[pos((t-1)/2)]=1;f.b[pos(t/2)]=1;
   }
   auto mass=[&](int i){return f.a[i]*f.a[i]+f.b[i]*f.b[i];};
   double total=0;int p=0;
   for(int i=0;i<N;i++){
     total+=mass(i);if(mass(i)>mass(p))p=i;
   }
   auto core=[&](int i){double m=mass(i);for(int j:g[i])m+=mass(j);return m/total;};
   assert(total>0&&isfinite(total));
   cout<<"S "<<n<<" "<<mode<<" "<<kick<<" "<<t<<" "<<p<<" "<<core(p)<<" "<<core(0)<<" "<<total<<" "<<f.b[0]<<"\n";
   if(mode!=2)f.step(mode==1);
 }
}
void pairrun(double kick,int sign,bool free){
 State l,r,m;
 l.seed(-3,1,kick);r.seed(3,-1,kick,sign);m.seed(-3,1,kick);m.seed(3,-1,kick,sign);
 double maxerr=0,maxin=0,ratio=0,remain=0,start=0;int first=0;
 for(int t=1;t<=96;t++){
   double err=0,wt=0;
   for(int i=0;i<N;i++){
     double y=m.b[i]-l.b[i]-r.b[i];err+=y*y;
     wt+=m.b[i]*m.b[i]+m.a[i]*m.a[i];
   }
   if(t==1)start=wt;
   double e=sqrt(err/start);
   if(!first&&e>1e-10)first=t;
   maxerr=max(maxerr,e);
   maxin=max(maxin,abs(m.b[0]));
   ratio=max(ratio,wt/start);
   assert(isfinite(wt)&&wt>0);
   if(t>64){
     double s=0;
     for(int x:{-3,3}){
       int i=pos(x);
       auto mass=[&](int j){return m.a[j]*m.a[j]+m.b[j]*m.b[j];};
       s+=mass(i);for(int j:g[i])s+=mass(j);
     }
     remain+=s/wt/32;
   }
   l.step(free);r.step(free);m.step(free);
 }
 cout<<"P "<<n<<" "<<free<<" "<<kick<<" "<<sign<<" "<<first<<" "<<maxerr<<" "<<maxin<<" "<<ratio<<" "<<remain<<"\n";
}
int main(){
 cout<<setprecision(16);
 for(int q:{13,23,31}){
  n=q;N=n*n*n;g.clear();
  for(int x=0;x<n;x++)for(int y=0;y<n;y++)for(int z=0;z<n;z++)
   g.push_back({pos(x+1,y,z),pos(x-1,y,z),pos(x,y+1,z+x),pos(x,y-1,z-x)});
  for(int j=-16;j<=16;j++)single(j/16.,0);
  single(.014,0);single(.5,1);single(0,2);
  for(int s:{1,-1}){
   for(double k:{0.,.014,.125,.25,.5,1.})pairrun(k,s,false);
   pairrun(.5,s,true);
  }
 }
}
'''
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'motion'
    subprocess.run([os.getenv('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=source,text=True,check=True)
    raw=subprocess.check_output([exe],text=True).splitlines()
from collections import defaultdict
runs=defaultdict(list)
pairs=[]
for line in raw:
    kind,q,mode,k,*vals=line.split()
    if kind=='S':
        runs[int(q),int(mode),float(k)].append(list(map(float,vals)))
    else:
        row=dict(n=int(q),free=bool(int(mode)),kick=float(k))
        row.update(zip(('sign','first_interaction','max_defect','max_origin','max_squared_gain','final_core'),map(float,vals)))
        pairs.append(row)
        if row['free']:assert row['max_defect']<1e-10
singles=[]
for (n,m,k),t in runs.items():
    assert len(t)==128
    def pt(p):return int(p)//n**2,int(p)//n%n,int(p)%n
    def step(p,r):
        x,y,z=pt(p);a,b,c=pt(r)
        return next((i for i,j in ((0,(x,y,z)),(1,((x+1)%n,y,z)),(-1,((x-1)%n,y,z)),(0,(x,(y+1)%n,(z+x)%n)),(0,(x,(y-1)%n,(z-x)%n))) if j==(a,b,c)),None)
    gain=max(row[4] for row in t)/t[0][4]
    best=0;hits=[];relaxed=0
    for i in range(len(t)-11):
        w=t[i:i+12]
        if min(row[2] for row in w)<.5:continue
        dx=[step(a[1],b[1]) for a,b in zip(w,w[1:])]
        if None in dx:continue
        relaxed=max(relaxed,abs(sum(dx)))
        if max(row[4] for row in w)>16*t[0][4]:continue
        best=max(best,abs(sum(dx)))
        if abs(sum(dx))>=4:hits.append(i+1)
    row=dict(n=n,mode=('nonlinear','free','synthetic')[m],kick=k,max_gain=gain,
             peak_off_site=sum(r[1]!=0 for r in t),best_x=best,best_no_gain_limit=relaxed,hits=hits,
             mean_tail_core=sum(r[2] for r in t[-32:])/32,
             mean_tail_origin=sum(r[3] for r in t[-32:])/32,
             peak_trace=[int(r[1]) for r in t],center_tick4=t[3][-1])
    singles.append(row)
    if m==2:assert hits
    if k==.014:assert not row['peak_off_site']
for n in (13,23,31):
    s=[r for r in singles if r['n']==n and r['mode']=='nonlinear']
    print('relaxed',max(r['best_no_gain_limit'] for r in s));print(n,len(s),sum(r['peak_off_site']>0 for r in s),sum(bool(r['hits']) for r in s),max(r['best_x'] for r in s),sum(r['max_gain']>16 for r in s),sum(r['mean_tail_core']<.2 for r in s))
for r in singles:
    if r['n']==31 and r['kick'] in (0,.014,.125,.25,.5,1.):print(r['mode'],r['kick'],r['peak_off_site'],r['best_x'],*(round(r[f],5) for f in ('mean_tail_core','mean_tail_origin','max_gain')))
for r in pairs:
    if r['n']==31:print(*(round(v,5) for v in r.values()))
Path(__file__).with_name('results.json').write_text(json.dumps(dict(singles=singles,pairs=pairs),indent=2)+'\n')
