"""Minimally coupled sine-Gordon on a static lapse. Run via python3 run.py."""
import math,json,os,subprocess,tempfile
from pathlib import Path
source=r'''
#include <cmath>
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
int fold;
double N(double x){
  double t=acos(-1.)*fold*(x+12)/12;
  return exp(-.14+.055*cos(t)-.008*pow(sin(t),3));
}
void run(double ell,int m,int box=48,bool rigid=false,bool match=false){
  double h=ell/m,dt=.5*h, pi=acos(-1.),v=.4,g=1/sqrt(1-v*v);
  if(match){
    double lo=g,hi=2*g;
    for(int j=0;j<55;j++){
      double A=(lo+hi)/2,integral=0;
      for(int k=-2000;k<2000;k++){
        double s=.01*(k+.5);
        integral+=.01*N(-12+ell*s/A)/pow(cosh(s),2);
      }
      double energy=2*((1+v*v)*A+1/A)*integral;
      if(energy<8*N(-12)*g)lo=A;else hi=A;
    }
    g=(lo+hi)/2;
  }
  int M=round(box/h),end=2*M;
  vector<double> prev(end+1),q(prev),z(prev),a(prev),r(prev),l(prev),B(prev),face(prev);
  for(int i=0;i<=end;i++){
    double x=h*(i-M),s=g*(x+12)/ell;
    a[i]=N(x); face[i]=N(x+.5*h);
    q[i]=4*atan(exp(s));r[i]=.25*a[i]*face[i];l[i]=.25*a[i]*N(x-.5*h);
    B[i]=pow(a[i]*dt/ell,2);
    double velocity=-2*g*v*(rigid?N(-12):a[i])/(ell*cosh(s));
    prev[i]=q[i]-dt*velocity;
  }
  auto acc=[&](int i){return r[i]*(q[i+1]-q[i])+l[i]*(q[i-1]-q[i])-B[i]*sin(q[i]);};
  for(int i=1;i<end;i++)prev[i]+=.5*acc(i);
  prev[0]=q[0]=z[0]=0;prev[end]=q[end]=z[end]=2*pi;
  int idx=M-round(12/h),target=M+round(12/h);
  double E0=0,drift=0,old=0;
  for(int n=0;n*dt<=85;n++){
    for(int i=1;i<end;i++)z[i]=2*q[i]-prev[i]+acc(i);
    while(q[idx]>=pi)--idx;
    while(q[idx+1]<pi)++idx;
    double pos=h*(idx-M+(pi-q[idx])/(q[idx+1]-q[idx]));
    bool done=pos>=12;
    if(n%(2*m)==0||done){
      double e=0;
      for(int i=1;i<end;i++){
        double ux=(q[i+1]-q[i])/h,ut=(z[i]-prev[i])/(2*dt);
        e+=.5*(ut*ut/a[i]+face[i]*ux*ux)+a[i]*(1-cos(q[i]))/(ell*ell);
      }
      e*=h*ell;
      if(!n)E0=e;
      drift=max(drift,abs(e-E0)/E0);
      if(done){
        double tc=(n-1+(12-old)/(pos-old))*dt;
        printf("%d %.9g %d %d %d %.15g %.15g %.15g %.15g %.15g %d %.15g\n",fold,ell,m,box,rigid,tc,E0,e,drift,(pos-old)/(dt*N(12)),match,g);
        return;
      }
    }
    old=pos;prev.swap(q);q.swap(z);
  }
  exit(1);
}
int main(){
  for(fold=1;fold<=4;fold*=2){
    for(double ell:{1.,.5}){
      for(int m:{8,16,32,64})run(ell,m);
      run(ell,32,48,true);
    }
    run(1.,32,80);
  }
  for(fold=1;fold<=4;fold*=2)for(int m:{32,64})run(1.,m,48,false,true);
}
'''


def geodesic(k,n=16384):
    B=math.exp(-.085)
    eps=B/math.sqrt(1-.4**2)
    T=0.
    rho=1.
    for j in range(n):
        a=math.pi*k/12
        t=24*a*(j+.5)/n
        u,v=math.sin(t),math.cos(t)
        g=.14-.055*v+.008*u**3
        d2=a*a*(.055*v+.024*u*(2*v*v-u*u))
        rho=min(rho,.45**2*g-.35**2*d2)
        z=math.exp(-g)
        T+=24/(n*z*math.sqrt(1-(z/eps)**2))
    return dict(k=k,T=T,energy=8*eps,sampled_min_source=rho)

def main():
    geo=[geodesic(k) for k in [1,2,4]]
    T=geo[0]['T']
    assert all(abs(row['T']-T)<1e-9 and row['sampled_min_source']>.006 for row in geo)
    with tempfile.TemporaryDirectory() as temp:
        exe=Path(temp)/'kink'
        subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-x','c++','-','-o',str(exe)],input=source,text=True,check=True)
        raw=subprocess.check_output([exe],text=True)
    runs=[]
    print(geo)
    for line in raw.splitlines():
        k,ell,m,box,rigid,t,e0,e,drift,v,matched,g=map(float,line.split())
        runs.append(dict(matched=bool(matched),shape=g,k=int(k),width=ell,m=int(m),box=int(box),rigid=bool(rigid),transit=t,delay=t-T,
             energy_initial=e0,energy_final=e,relative_energy_drift=drift,arrival_local_velocity=v))
    table=[]
    for i in range(3):
        for j in range(2):
            off=11*i+5*j
            a,b,c,d,rigid=runs[off:off+5]
            def ext(key):return (4*d[key]-c[key])/3
            t=ext('transit')
            spread=abs(t-(4*c['transit']-b['transit'])/3)
            order=math.log2(abs((b['transit']-c['transit'])/(c['transit']-d['transit'])))
            table.append(dict(k=d['k'],width=d['width'],order=order,extrapolated=t,delay=t-T,
                          extrapolation_spread=spread,energy=ext('energy_initial'),drift=d['relative_energy_drift'],
                          rigid_start_effect=rigid['transit']-c['transit'],
                          box_shift=(runs[11*i+10]['transit']-c['transit']) if j==0 else None))
            print(table[-1])
    matched=[]
    for i in range(33,39,2):
        c,d=runs[i:i+2]
        t=(4*d['transit']-c['transit'])/3
        energy=(4*d['energy_initial']-c['energy_initial'])/3
        matched.append(dict(k=c['k'],shape=c['shape'],t=t,delay=t-T,energy=energy))
        assert abs(energy-geo[0]['energy'])<1e-6
    print(matched)
    assert all(1.9<x['order']<2.1 and x['extrapolation_spread']<1e-5 for x in table)
    assert all(x['drift']<2e-7 for x in table)
    Path('results.json').write_text(json.dumps(dict(matched=matched,point=geo,runs=runs,comparison=table),indent=2)+'\n')
if __name__=='__main__':main()
