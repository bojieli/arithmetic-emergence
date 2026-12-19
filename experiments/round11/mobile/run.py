from pathlib import Path
import os,subprocess,tempfile,concurrent.futures,json
source=r"""
#include <array>
#include <vector>
#include <complex>
#include <cmath>
#include <map>
#include <cstdio>
#include <cstdlib>
using namespace std;
using C=complex<double>;using Q=array<int,4>;using V=vector<C>;
int main(int argc,char**argv){
 int R=atoi(argv[1]),ax=atoi(argv[2]),profile=atoi(argv[3]),sub=atoi(argv[4]);
 double A=atof(argv[5]),k=atof(argv[6])*acos(-1)/4;
 vector<Q> q{{0,0,0,0}};vector<int>d{0};map<Q,int> id{{q[0],0}};vector<array<int,6>>e;
 for(int i=0;i<(int)q.size();i++){
  auto [x,y,w,z]=q[i];array<Q,6>nb{{{x+1,y,w,z},{x-1,y,w,z},{x,y+1,w,(z+x+120)%12},{x,y-1,w,(z-x+120)%12},{x,y,w+1,z},{x,y,w-1,z}}};
  array<int,6> r;int k=0;
  for(auto b:nb){if(!id.count(b)&&d[i]<R){id[b]=q.size();q.push_back(b);d.push_back(d[i]+1);}r[k++]=id.count(b)?id[b]:-1;}e.push_back(r);
 }
 int n=q.size();V u(n,1.),v(n),s(n),b(n); vector<double>h(n);
 for(int j=-1;j<=1;j++){
   Q t{};t[ax]=j;
   double weight=(profile==1?(j<0?0.:1.):(j==0?1.:.65));
   u[id.at(t)]+=polar(A*weight,k*j);
 }
 auto deriv=[&](const V&f){for(int i=0;i<n;i++){C a=(5+norm(f[i]))*f[i];for(int j:e[i])a-=j<0?C(1.):f[j];b[i]=C(a.imag(),-a.real());}};
 for(int t=0;t<=sub*4;t++){
 if(t%(sub/32)==0){
 double E=0,core=0,x=0,far=0,ahead=0,back=0;int best=0;
 for(int i=0;i<n;i++){
 h[i]=.5*pow(norm(u[i])-1,2);for(int j:e[i])h[i]+=(j<0?1.:.5)*norm(u[i]-(j<0?C(1.):u[j]));
 E+=h[i];if(d[i]<=1)core+=h[i];x+=q[i][ax]*h[i];}
 for(int i=0;i<n;i++)if(d[i]>=3&&d[i]<R){
    double f=h[i];for(int j:e[i])f+=h[j];
    if(f>far)far=f,best=i;
    if(q[i][ax]>=3)ahead=max(ahead,f);
    if(q[i][ax]<=-3)back=max(back,f);
 }
 printf("%.12g %.12g %.12g %.12g %.12g %.12g %.12g %d %d %d %d\n",t/double(sub),E,core/E,far/E,ahead/E,back/E,x/E,q[best][0],q[best][1],q[best][2],q[best][3]);}
 if(t==sub*4)break;
 v=u; s=u;
 for(int k=0;k<4;k++){deriv(v);for(int i=0;i<n;i++){s[i]+=b[i]*((k==0||k==3?1.:2.)/(6*sub));v[i]=u[i]+b[i]*((k==2?1.:.5)/sub);}}
 u.swap(s);}
}
"""
def run(cfg):
    raw=subprocess.check_output([exe,*map(str,cfg)],text=True)
    v=[list(map(float,line.split())) for line in raw.splitlines()]
    r,a,p,m,A,k=cfg
    peak=max(v,key=lambda t:t[3])
    return dict(R=r,axis='XYW'[a],profile=p,inverse_dt=m,A=A,phase_pi_over_4=k,
        initial_E=v[0][1],drift=max(abs(t[1]/v[0][1]-1) for t in v),
        initial_core=v[0][2],final_core=v[-1][2],min_core=min(t[2] for t in v),
        far=peak[3],time=peak[0],where=peak[7:],ahead=max(t[4] for t in v),back=max(t[5] for t in v),
        centroid_shift=v[-1][6]-v[0][6],trace=v[::8])
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'mobile'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=source,text=True,check=True)
    with concurrent.futures.ThreadPoolExecutor(7) as pool:
        base=[(10,ax,p,128 if A<=2.5 else 256,A,k) for ax in (0,2) for p in (0,1) for A in (.5,1.5,2.,2.5,3.,4.) for k in (1,2,3)]
        rows=list(pool.map(run,base))
        def key(i):return rows[i]['far']
        picks=sorted(set([max(range(len(rows)),key=key)]+[max([i for i,c in enumerate(base) if c[1]==ax and c[2]==p and c[4]==A],key=key) for ax in (0,2) for p in (0,1) for A in (.5,2.5,4.)]))
        controls=[(r2,ax,p,m2,A,k) for i in picks for r,ax,p,m,A,k in [base[i]] for r2,m2 in [(14,m),(10,2*m)]]
        controls+=[(10,ax,p,m,A,-k) for i in picks for r,ax,p,m,A,k in [base[i]] if p==0]
        extra=list(pool.map(run,controls))
out=dict(base=rows,selected_indices=picks,controls=extra,fields='time energy initial_region_fraction far ahead back centroid best_x best_y best_w best_z')
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=1)+'\n')
print(len(rows),len(extra),max(s['drift'] for s in rows+extra),min(s['initial_core'] for s in rows))
print({k:v for k,v in max(rows,key=lambda r:r['far']).items() if k!='trace'})
