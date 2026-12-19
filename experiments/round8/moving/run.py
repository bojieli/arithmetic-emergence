"""Logarithmic Klein-Gordon Q-ball. Python 3 and standard C++17."""
from pathlib import Path
import math,os,json,tempfile,subprocess
source=r'''
#include <vector>
#include <cstdio>
#include <cmath>
#include <algorithm>
#include <cassert>
using namespace std;
struct Z{
 double a,b;
 Z operator+(Z o)const{return {a+o.a,b+o.b};}
 Z operator-(Z o)const{return {a-o.a,b-o.b};}
 Z operator*(double x)const{return {x*a,x*b};}
 double dot(Z o)const{return a*o.a+b*o.b;}
 double im(Z o)const{return a*o.b-b*o.a;}
 double sq()const{return dot(*this);}
};
void solve(int m,double v=.4,double cut=1e-12,int pad=0,bool linear=false,double kick=0){
 const int X=(8+pad)*m,R=(6+pad)*m,Y=2*R+1,D=Y*Y,N=(2*X+1)*D;
 const double h=1./m,dt=.4*h,w=2.,g=1./sqrt(1.-v*v),fmin=1-log(cut);
 const int steps=25*m;
 vector<Z> q(N),old(N),next(N);
 auto exact=[&](double x,double y,double z,double t){
   double xp=g*(x-v*(t-5)),tp=g*((t-5)-v*x);
   double amp=exp(-.5*(xp*xp+y*y+z*z));
   return Z{amp*cos(w*tp),amp*sin(w*tp)};
 };
 auto lap=[&](int i){return (q[i-1]+q[i+1]+q[i-Y]+q[i+Y]+q[i-D]+q[i+D]-q[i]*6)*(m*m);};
 auto coeff=[&](double s){return linear?4.:(s>cut?1-log(s):fmin);};
 auto potential=[&](double s){return linear?4*s:(s>cut?s*(2-log(s))-cut:s*fmin);};
 for(int j=-X+1;j<X;j++)for(int k=-R+1;k<R;k++)for(int l=-R+1;l<R;l++){
   int i=(j+X)*D+(k+R)*Y+l+R;
   q[i]=exact(j*h,k*h,l*h,0)*(1+kick*((j+k+l)%2?1:-1));
 }
 for(int j=-X+1;j<X;j++)for(int k=-R+1;k<R;k++)for(int l=-R+1;l<R;l++){
   int i=(j+X)*D+(k+R)*Y+l+R;
   Z u=q[i],vel=u*(g*g*v*(j*h+5*v))+Z{-u.b,u.a}*(g*w);
   old[i]=u-vel*dt+(lap(i)-u*coeff(u.sq()))*(.5*dt*dt);
 }
 double angle=0,last=0,maxSeen=0;
 for(int n=0;n<=steps;n++){
   int tick=n/(steps/10);
   double t=n*dt;
   for(int j=1;j<2*X;j++)for(int k=1;k<2*R;k++)for(int i=j*D+k*Y+1;i<j*D+k*Y+2*R;i++)
       {double s=q[i].sq();maxSeen=max(s,maxSeen);next[i]=q[i]*2-old[i]+(lap(i)-q[i]*coeff(s))*(dt*dt);}
   if(n%(steps/10)==0){
     double wt=0,c=0,sx=0,sy=0,sz=0,E=0,Q=0,P=0,err=0,target=0,inside=0,peak=0;
     Z proj{},local{};
     for(int j=-X+1;j<X;j++){
       double x=j*h,theta=-w*g*v*(x-v*(t-5));
       Z carrier={cos(theta),sin(theta)};
       for(int k=-R+1;k<R;k++)for(int l=-R+1;l<R;l++){
         int i=(j+X)*D+(k+R)*Y+l+R;
         Z u=q[i],ut=(next[i]-old[i])*(.5/dt);
         double s=u.sq(),y=k*h,z=l*h;
         local=local+u*s;wt+=s;c+=x*s;sx+=x*x*s;sy+=y*y*s;sz+=z*z*s;
         E+=.5*(ut.sq()-u.dot(lap(i))+potential(s));
         Q+=u.im(next[i])/dt;
         P-=ut.dot(q[i+D]-q[i-D])*(.5*m);
         double r2=pow(g*(x-v*(t-5)),2)+y*y+z*z;
         double amp=exp(-.5*r2);
         proj=proj+Z{carrier.dot(u),carrier.im(u)}*amp;
         if(r2<=4)inside+=s;
         peak=max(peak,s);
         target+=amp*amp;
       }
     }
     double phase=atan2(local.b,local.a);
     if(n)angle+=remainder(phase-last,2*acos(-1.));
     last=phase;
     double norm=h*h*h;
     double overlap=hypot(proj.a,proj.b)/sqrt(target*wt);
     double raw=sqrt(max(0.,(wt+target-2*(proj.a*cos(w*(t-5)/g)+proj.b*sin(w*(t-5)/g)))/target));
     c/=wt;
     assert(isfinite(E)&&isfinite(Q)&&wt>0);
     printf("%d %.10g %.12g %d %d %.10g %d %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g\n",
       m,v,cut,pad,linear,kick,tick,c,sqrt(sx/wt-c*c),sqrt(sy/wt),sqrt(sz/wt),E*norm,Q*norm,P*norm,inside/wt,sqrt(peak),overlap,raw,angle,wt*norm,maxSeen);
   }
   old.swap(q);q.swap(next);
 }
}
int main(){
 for(int m:{2,4,8})solve(m);
 solve(4,0.);solve(4,.4,1e-12,3);solve(4,.4,1e-4);solve(4,.4,1e-8);
 solve(4,.4,1e-12,0,false,.001);
 solve(4,.4,1e-12,4,true);
}
'''
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'moving'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=source,text=True,check=True)
    raw=subprocess.check_output([exe],text=True).splitlines()
fields='m v floor padding linear grid_noise tick x sigma_x sigma_y sigma_z energy charge momentum core peak overlap field_error phase intensity max_seen_squared'.split()
rows=[dict(zip(fields,map(float,l.split()))) for l in raw]
assert len(rows)==99
runs=[]
for i in range(0,len(rows),11):
    t=rows[i:i+11];a=t[0];b=t[-1]
    v=a['v'];g=(1-v*v)**-.5
    r=dict(m=a['m'],v=v,floor=a['floor'],padding=a['padding'],linear=bool(a['linear']),grid_noise=a['grid_noise'],
      dx=b['x']-a['x'],x_error=b['x']-5*v,phase_error=b['phase']-20/g,
      energy_drift=max(abs(p['energy']/a['energy']-1) for p in t),
      charge_drift=max(abs(p['charge']/a['charge']-1) for p in t),
      min_overlap=min(p['overlap'] for p in t),
      max_field_error=max(p['field_error'] for p in t),trace=t)
    runs.append(r)
    print(*(round(r[k],8) for k in ('m','v','floor','padding','linear','grid_noise','dx','phase_error','energy_drift','charge_drift','min_overlap','max_field_error')),*(round(b[k],8) for k in ('sigma_x','sigma_y','sigma_z','energy','charge','momentum','core')))
g=1/math.sqrt(.84);unit=math.pi**1.5
pred=dict(charge=2*unit,energy=4.5*unit*g,momentum=4.5*unit*g*.4,phase=20/g,sigma_x=1/(math.sqrt(2)*g),sigma_transverse=1/math.sqrt(2))
print(pred)
orders={}
for k in ('x_error','max_field_error','phase_error'):
    orders[k]=[math.log2(abs(runs[j][k]/runs[j+1][k])) for j in range(2)]
    assert orders[k][-1]>1.8
assert all(r['charge_drift']<1e-10 for r in runs)
assert max(t['max_seen_squared'] for t in rows)<2
assert all(a['x']<b['x'] for a,b in zip(runs[2]['trace'],runs[2]['trace'][1:]))
assert runs[2]['min_overlap']>.999 and runs[-1]['trace'][-1]['core']<.1
print(orders, max(r['charge_drift'] for r in runs),max(t['max_seen_squared'] for t in rows))
print('pad',runs[4]['dx']-runs[1]['dx'])
Path(__file__).with_name('results.json').write_text(json.dumps(dict(prediction=pred,observed_orders=orders,runs=runs),indent=2)+'\n')
