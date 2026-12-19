"""Moving sine-Gordon clock. Run with Python 3 and a C++17 compiler."""
import math,json,os,subprocess,tempfile
from pathlib import Path
source=r'''
#include <vector>
#include <cmath>
#include <cstdio>
#include <cassert>
#include <algorithm>
using namespace std;
void run(double ell,int m,double w,bool flat=false,int box=32){
 const double v=.4,g=1/sqrt(1-v*v),eta=sqrt(1-w*w),dt=.5*ell/m,h=2*dt,pi=acos(-1.);
 auto lapse=[&](double x){return flat?1.:1-.25/pow(cosh(x/6),2);};
 int mid=round(box/h),end=2*mid;
 vector<double> q(end+1),z(q),old(q),a(q),face(q),pot(q),x(q);
 for(int i=0;i<=end;i++){
   x[i]=(i-mid)*h;
   a[i]=lapse(x[i]);face[i]=lapse(x[i]+h/2);
   double d=g*(x[i]+12)/ell,s=eta*d,p=-w*v*d,y=eta/w*sin(p)/cosh(s);
   q[i]=4*atan(y);
   double vel=4*a[i]*g*eta/ell*(cos(p)+eta/w*v*sin(p)*tanh(s))/cosh(s)/(1+y*y);
   old[i]=q[i]-dt*vel;
 }
 q[0]=q[end]=old[0]=old[end]=0;
 auto change=[&](int i){
   return .25*a[i]*(face[i]*(q[i+1]-q[i])+face[i-1]*(q[i-1]-q[i])-a[i]*sin(q[i])/(m*m));
 };
 for(int i=1;i<end;i++)old[i]+=.5*change(i);
 double E0=0,drift=0,cent0=0,last=-100,first=0,prev=0,unwrapped=0,elapsed=0,lastRate=0,mins=9,maxt=0;
 for(int t=0;t*dt<75;t++){
   double E=0,X=0,F=0;
   for(int i=1;i<end;i++){
     z[i]=2*q[i]-old[i]+change(i);
     double ut=(z[i]-old[i])/(2*dt),ux=(q[i+1]-q[i])/h;
     double en=.5*ut*ut/a[i]+a[i]*(1-cos(q[i]))/(ell*ell);
     double edge=.5*face[i]*ux*ux;
     E+=en+edge;X+=x[i]*en+(x[i]+h/2)*edge;
     F-=a[i]*ut*(q[i+1]-q[i-1])/(2*h);
   }
   X/=E;
   double n=lapse(X),u=F/E/n,rate=n*sqrt(1-u*u);
   E*=h*ell;
   double j=mid+X/h;int k=floor(j);double f=j-k;
   auto phasePart=[&](int i){return (z[i]-old[i])/(2*dt)/n+u*(q[i+1]-q[i-1])/(2*h);};
   double U=q[k]+f*(q[k+1]-q[k]);
   double dU=(phasePart(k)*(1-f)+phasePart(k+1)*f)/sqrt(1-u*u);
   double S=w*tan(U/4)/eta,C=ell*dU*(1+pow(tan(U/4),2))/(4*eta);
   double phase=atan2(S,C);
   mins=min(mins,hypot(S,C));maxt=max(maxt,hypot(S,C));
   if(!t){E0=E;cent0=X;first=prev=phase;}
   drift=max(drift,abs(E-E0)/E0);
   double diff=remainder(phase-prev,2*pi);
   assert(abs(diff)<.3&&abs(u)<1.);
   if(X>=12){
     double d=(12-last)/(X-last);
     double angle=unwrapped+d*diff;
     double core=0;
     for(int i=1;i<end;i++)if(abs(x[i]-X)<=4*ell/eta){
       double ut=(z[i]-old[i])/(2*dt),ux=(q[i+1]-q[i])/h;
       core+=.5*ut*ut/a[i]+a[i]*(1-cos(q[i]))/(ell*ell)+.5*face[i]*ux*ux;
     }
     core*=h*ell/E;
     printf("%.12g %d %.12g %d %d %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g\n",ell,m,w,flat,box,(t-1+d)*dt,angle/(2*pi),ell*angle/w,elapsed+dt*d*(lastRate+.5*d*(rate-lastRate)),E0,E,drift,cent0+12,mins,maxt,first,core);
     return;
   }
   if(t)elapsed+=dt*.5*(rate+lastRate);
   last=X;prev=phase;unwrapped+=diff;lastRate=rate;
   old.swap(q);q.swap(z);
 }
 assert(false);
}
int main(){
 for(double ell:{1.,.5,.25,.125})for(int m:{8,16,32})run(ell,m,.8);
 for(int m:{8,16,32})run(.5,m,.8,true);
 for(int m:{8,16,32})run(.25,m,.6);
 run(.25,64,.6);run(1,16,.8,false,48);
}
'''
def point(n):
    def N(x):return 1-.25/math.cosh(x/6)**2
    e=N(-12)/math.sqrt(.84)
    t=s=0
    for j in range(n+1):
        a=N(-12+24*j/n)
        w=(1 if j in (0,n) else 4 if j%2 else 2)*8/n
        q=w/(a*math.sqrt(1-(a/e)**2))
        t+=q;s+=q*a*a/e
    return t,s,e
T,S,e=point(16384)
assert abs(T-50.439168884)<1e-8 and abs(S-37.35433492)<1e-8
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'clock'
    subprocess.run([os.getenv('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=source,text=True,check=True)
    raw=subprocess.check_output([exe],text=True)
names='ell m omega flat box transit cycles clock_tau centroid_tau E0 E1 max_energy_drift center_offset min_radius max_radius phase0 arrival_core'.split()
rows=[dict(zip(names,map(float,l.split()))) for l in raw.splitlines()]
summary=[]
for i in (0,3,6,9,12,16):
    a,b,c=rows[i:i+3]
    ext=lambda k:(4*c[k]-b[k])/3
    spread=lambda k:abs(ext(k)-(4*b[k]-a[k])/3)
    w=c['omega'];ell=c['ell']
    t,s,g=(60,60*math.sqrt(.84),1/math.sqrt(.84)) if c['flat'] else (T,S,e)
    r=dict(ell=ell,omega=w,flat=bool(c['flat']),transit=ext('transit'),delay=ext('transit')-t,
      cycles=ext('cycles'),expected_cycles=w*s/(2*math.pi*ell),clock=ext('clock_tau'),error=ext('clock_tau')-s,
      centroid_tau=ext('centroid_tau'),E0=ext('E0'),expected_E=16*g*math.sqrt(1-w*w),time_spread=spread('transit'),clock_spread=spread('clock_tau'))
    summary.append(r)
    print(r, 'fine drift',c['max_energy_drift'], c['min_radius'],c['max_radius'],c['center_offset'])
print('box',rows[1]['transit']-rows[-1]['transit'],rows[1]['clock_tau']-rows[-1]['clock_tau'])
assert max(abs(summary[4][f]) for f in ('delay','error'))<1e-4
assert min(r['min_radius'] for r in rows)>.65
assert all(r['max_energy_drift']<.002 for r in rows)
print('core',[(r['ell'],r['omega'],r['arrival_core']) for r in rows if r['m']==32])
Path(__file__).with_name('results.json').write_text(json.dumps(dict(point_t=T,point_tau=S,summary=summary,runs=rows),indent=2)+'\n')
