"""Static-source inversion on a finite-interval line. Python 3.10+, C++17."""
import json,subprocess,tempfile,os
from pathlib import Path
src=r"""
#include <algorithm>
#include <cmath>
#include <vector>
#include <iostream>
#include <iomanip>
using namespace std;
const double m=.45,c=.35;
int main(){
cout<<setprecision(16);
for(int r:{5,10,20})for(int mode:{0,1,2,3}){
 double h=1./r,dt=h/6;int n=128*r;
 vector<double> g(n),goal(n),N(n),v(n),p(n),s(n),I(n),q(n),lap(n),F(n);
 auto prev=[=](int i){return (i+n-1)%n;};
 auto next=[=](int i){return (i+1)%n;};
 auto square=[](double x){return x*x;};
 for(int i=0;i<n;i++){
   double x=(i-n/2)*h;
   for(int j=-1;j<=1;j++)goal[i]-=log1p(-.25/square(cosh((x+128*j)/6)));g[i]=goal[i];
 }
 double mn=1,mx=0;
 for(int i=0;i<n;i++){
   double rho=m*m*g[i]-c*c*(goal[next(i)]-2*goal[i]+goal[prev(i)])/(h*h);
   I[i]=rho*exp(g[i]);mn=min(mn,I[i]);mx=max(mx,I[i]);
   p[i]=sqrt(2*I[i]);
 }
 if(mode==2)for(int i=0;i<n;i++)g[i]+=.01*exp(-square((i-n/2)*h/2));
 if(mode==3)for(int i=0;i<n;i++)g[i]=0;
 auto rates=[&](){for(int i=0;i<n;i++)N[i]=exp(-g[i]);};
 auto potential=[&](){
   for(int i=0;i<n;i++){
      int j=next(i),z=prev(i);
      double a=(s[j]-s[i])/h,b=(s[i]-s[z])/h;
      double f=c*c*(g[j]-2*g[i]+g[z])/(h*h)-m*m*g[i];
      if(!mode){
         p[i]+=.25*dt*((N[i]+N[j])*a-(N[i]+N[z])*b)/h;
         f+=.25*N[i]*(a*a+b*b);
      }else f+=N[i]*I[i];
      v[i]+=.5*dt*f;
   }
 };
 auto kinetic=[&](){
   if(!mode) for(int i=0;i<n;i++){
     s[i]+=.5*dt*N[i]*p[i];
     v[i]+=.25*dt*N[i]*p[i]*p[i];
   }
   else for(int i=0;i<n;i++)q[i]+=.5*dt*N[i]; // cyclic angle, action invariant
 };
 auto energy=[&](){
   double z=0;
   for(int i=0;i<n;i++){
      int j=next(i);
      z+=.5*(square(v[i])+square(m*g[i])+square(c*(g[j]-g[i])/h));
      z+=mode?N[i]*I[i]:.5*N[i]*square(p[i])+.25*(N[i]+N[j])*square((s[j]-s[i])/h);
   }
   return z*h;
 };
 rates();double H=energy(),drift=0,err=0,rms=0,clock=0;
 cout<<r<<' '<<mode<<' '<<mn<<' '<<mx<<' '<<H;
 for(int it=0;it<=24*r*6;it++){
   if(it%(6*r)==0){
     drift=max(drift,abs(energy()-H)/H);
     for(int i=0;i<n;i++)err=max(err,abs(g[i]-goal[i]));
     if(it%(6*r*6)==0)cout<<' '<<N[n/2];
   }
   if(it==24*r*6)break;
   clock+=N[n/2]*dt/2;
   potential();kinetic();
   for(int i=0;i<n;i++)g[i]+=dt*v[i];
   rates();kinetic();potential();
   clock+=N[n/2]*dt/2;
 }
 for(int i=0;i<n;i++)rms+=square(g[i]-goal[i]);
 cout<<' '<<drift<<' '<<err<<' '<<sqrt(rms/n)<<' '<<clock<<' '<<q[n/2]<<'\n';
}}
"""
with tempfile.TemporaryDirectory() as d:
    path=Path(d)/'a.cpp';path.write_text(src);exe=Path(d)/'s'
    subprocess.run([os.environ.get('CXX','clang++'),'-std=c++17','-O3',path,'-o',exe],check=True)
    text=subprocess.check_output([exe],text=True)
keys='inverse_h mode Emin Emax H N0 N6 N12 N18 N24 drift max_g_error rms24 clock angle'.split()
rows=[dict(zip(keys,map(float,row.split()))) for row in text.splitlines()]
assert len(rows)==12 and all(r['Emin']>0 for r in rows)
for r in rows:
    print(*(round(x,8) for x in r.values()))
    if r['mode']==1:assert r['max_g_error']<1e-10 and abs(r['angle']-18)<1e-10
    if r['mode']==0:assert r['max_g_error']>.1 and r['drift']<1e-4
    if r['mode']==2:assert r['max_g_error']<.02
    if r['mode']==3:assert r['rms24']>.001
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
