"""Reciprocal test and finite pulse. Python 3.10+ and C++17."""
import math,json,subprocess,os,tempfile
from pathlib import Path
src=r"""
#include <iostream>
#include <iomanip>
#include <vector>
#include <cmath>
#include <algorithm>
using namespace std;
int main(){
cout<<setprecision(15);
for(int r:{10,20,40})for(double A:{0.,.0125,.025,.05,.1,.2,.4}){
const int n=128*r,T=40*4*r;
double h=1./r,dt=h/4,c=.35,m=.45;
vector<double> E(n),B(n),g(n),N(n),base(n),N0(n),rho(n),v(n);
auto next=[=](int i){return (i+1)%n;};
auto prev=[=](int i){return (i+n-1)%n;};
auto sq=[](double x){return x*x;};
auto f=[&](double x){return pow(max(0.,1-sq((x+16)/2)),5);};
for(int i=0;i<n;i++){
 double x=(i-n/2)*h;
 for(int j=-1;j<=1;j++)base[i]-=log1p(-.25/sq(cosh((x+128*j)/6)));
 N0[i]=N[i]=exp(-base[i]);
}
for(int i=0;i<n;i++){
 double x=(i-n/2)*h;
 E[i]=f(x)/N[i];B[i]=f(x+h/2)/(.5*(N[i]+N[next(i)]));
 rho[i]=m*m*base[i]-c*c*(base[next(i)]+base[prev(i)]-2*base[i])/(h*h);
}
auto potential=[&](){
 for(int i=0;i<n;i++){
   int j=next(i),z=prev(i);
   E[i]-=.25*dt*((N[j]+N[i])*B[i]-(N[i]+N[z])*B[z])/h;
   double accel=c*c*(g[j]+g[z]-2*g[i])/(h*h)-m*m*g[i]+rho[i]*expm1(-g[i]);
   v[i]+=.5*dt*(accel+A*A*.25*N[i]*(sq(B[i])+sq(B[z])));
 }
};
auto kinetic=[&](){
 for(int i=0;i<n;i++){
   int j=next(i);
   B[i]-=.5*dt*(N[j]*E[j]-N[i]*E[i])/h;
   v[i]+=.25*dt*A*A*N[i]*sq(E[i]);
 }
};
double wave=0,field=0,scale=0,drift=0,maxField=0,maxDev=0;
auto diagnostic=[&](){
 wave=field=0;
 for(int i=0;i<n;i++){
   int j=next(i);
   wave+=h*(.5*N[i]*sq(E[i])+.25*(N[i]+N[j])*sq(B[i]));
   field+=h*(.5*(sq(v[i])+sq(m*g[i])+sq(c*(g[j]-g[i])/h))+rho[i]*(expm1(-g[i])+g[i]));
 }
};
diagnostic();scale=wave;
double area[2]={},tmean[2]={},D[2]={},clock[2]={};
double xray=-16,rt[2]={};auto speed=[&](double x){
 double s=x*r+n/2;int a=floor(s);return N[a]+(s-a)*(N[a+1]-N[a]);
};
for(int t=0;t<=T;t++){
 if(t%16==0){
   diagnostic();drift=max(drift,abs(wave+(A?field/(A*A):0.)-scale)/scale);
   maxField=max(maxField,field);
 }
 for(int j=0;j<2;j++){
   int i=n/2+(j?12:-12)*r;
   double w=sq(E[i])*(t==0||t==T?.5:1);
   area[j]+=w;tmean[j]+=w*t*dt;D[j]+=w*clock[j];
 }
 if(t==T)break;
 double speed0=speed(xray);
 for(int j=0;j<2;j++)clock[j]+=dt*.5*N[n/2+(j?12:-12)*r];
 potential();kinetic();
 for(int i=0;i<n;i++){
   g[i]+=dt*v[i];N[i]=N0[i]*exp(-g[i]);
   maxDev=max(maxDev,abs(N[i]-N0[i]));
 }
 double xnew=xray+.5*dt*(speed0+speed(xray+dt*speed0));
 for(int j=0;j<2;j++){
   double det=j?12:-12;
   if(xray<det&&xnew>=det)rt[j]=dt*(t+(det-xray)/(xnew-xray));
   clock[j]+=dt*.5*N[n/2+(j?12:-12)*r];
 }
 xray=xnew;kinetic();potential();
}
cout<<r<<' '<<A<<' '<<A*A*scale<<' '<<drift<<' '<<maxField<<' '<<field<<' '<<A*A*(scale-wave)<<' '<<maxDev<<' '<<tmean[1]/area[1]-tmean[0]/area[0]<<' '<<rt[1]-rt[0]<<' '<<D[1]/area[1]-D[0]/area[0]<<' '<<area[1]/area[0]<<'\n';
}}
"""
with tempfile.TemporaryDirectory() as d:
    path=Path(d)/'a.cpp';path.write_text(src);exe=Path(d)/'s'
    subprocess.run([os.environ.get('CXX','clang++'),'-std=c++17','-O3',path,'-o',exe],check=True)
    text=subprocess.check_output([exe],text=True)
keys='inverse_h amplitude initial_wave drift_rel_to_wave peak_support_gain final_support_gain wave_loss max_rate_change centroid ray endpoint_centroid detector_ratio'.split()
rows=[dict(zip(keys,map(float,row.split()))) for row in text.splitlines()]
assert len(rows)==21
for r in rows:
    if r['amplitude']==0:ref=r['centroid']
    r['shift']=r['centroid']-ref
    if r['amplitude']:r['slope']=r['shift']/r['amplitude']**2
for j in range(3):
    group=rows[j*7:j*7+7]
    assert all(r['drift_rel_to_wave']<3e-5 for r in group)
    assert all(a['centroid']<b['centroid'] and a['max_rate_change']<b['max_rate_change'] for a,b in zip(group,group[1:]))
    assert all(abs(r['wave_loss']-r['final_support_gain'])<=3e-5*r['initial_wave'] for r in group)
fine=rows[14:]
assert abs(fine[0]['ray']-24-4*math.sqrt(3)*math.atan(math.tanh(2)/math.sqrt(3)))<4e-6
assert abs(fine[2]['slope']/fine[1]['slope']-1)<.03
for x,y in zip(rows[7:14],fine):
    print(y['amplitude'],y['shift'],y.get('slope'),(4*y['shift']-x['shift'])/3,y['max_rate_change'],y['wave_loss'])
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
