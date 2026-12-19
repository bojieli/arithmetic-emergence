"""Minimally coupled sine-Gordon on a static lapse. Run via python3 run.py."""
import math,json,os,subprocess,tempfile
from pathlib import Path
source=r'''
#include <cmath>
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
double N(double x){return 1-.25/pow(cosh(x/6),2);}
void run(double ell,int m,int box=32,bool rigid=false){
  double h=ell/m,dt=.5*h, pi=acos(-1.),v=.4,g=1/sqrt(1-v*v);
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
        printf("%.9g %d %d %d %.15g %.15g %.15g %.15g %.15g\n",ell,m,box,rigid,tc,E0,e,drift,(pos-old)/(dt*N(12)));
        return;
      }
    }
    old=pos;prev.swap(q);q.swap(z);
  }
  exit(1);
}
int main(){
  for(double ell:{1.,.5,.25,.125})for(int m:{8,16,32,64})run(ell,m);
  run(1,32,48);run(.25,16,48);
  for(double ell:{1.,.5,.25,.125})run(ell,16,32,true);
}
'''
def lapse(x):return 1-.25/math.cosh(x/6)**2

def geodesic(n):
    eps=lapse(-12)/math.sqrt(1-.4**2)
    def f(x):
        a=lapse(x)
        return 1/(a*math.sqrt(1-(a/eps)**2))
    t=24/(3*n)*sum((1 if i in (0,n) else 4 if i%2 else 2)*f(-12+24*i/n) for i in range(n+1))
    return t,8*eps

def main():
    T,E=geodesic(16384)
    assert abs(T-geodesic(8192)[0])<1e-9
    with tempfile.TemporaryDirectory() as temp:
        exe=Path(temp)/'kink'
        subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-x','c++','-','-o',str(exe)],input=source,text=True,check=True)
        raw=subprocess.check_output([exe],text=True)
    runs=[]
    print(T,E)
    for line in raw.splitlines():
        ell,m,box,rigid,t,e0,e,drift,v=map(float,line.split())
        runs.append(dict(width=ell,m=int(m),box=int(box),rigid=bool(rigid),transit=t,delay=t-T,
             energy_initial=e0,energy_final=e,relative_energy_drift=drift,arrival_local_velocity=v))
        print(line,t-T)
    table=[]
    for i in range(0,16,4):
        coarse,a,b,c=runs[i:i+4]
        def ext(k):return (4*c[k]-b[k])/3
        t=ext('transit')
        d=abs(t-(4*b['transit']-a['transit'])/3)
        order=math.log2(abs((a['transit']-b['transit'])/(b['transit']-c['transit'])))
        table.append(dict(width=c['width'],order=order,extrapolated=t,delay=t-T,
                          extrapolation_spread=d,energy=ext('energy_initial'),delta_energy=ext('energy_initial')-E,
                          rigid_start_effect=runs[18+i//4]['transit']-a['transit']))
    assert all(1.9<x['order']<2.1 for x in table)
    assert all(abs(a['delay'])>abs(b['delay']) for a,b in zip(table,table[1:]))
    assert all(r['relative_energy_drift']<2e-5 for r in runs)
    S=1/math.cosh(2)**2
    coefficient=math.pi**2*(-S+1.5*S*S)/36*math.sqrt(1-.4**2)/3
    print(table,coefficient)
    Path('results.json').write_text(json.dumps(dict(energy_leading_coefficient=coefficient,point_time=T,point_energy=E,runs=runs,comparison=table),indent=2)+'\n')
if __name__=='__main__':main()
