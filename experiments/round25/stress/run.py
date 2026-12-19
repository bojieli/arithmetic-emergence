"""Homogeneous rotor and composite TT experiment. Python 3 and C++17."""
from math import sqrt, pi, log
import json, subprocess, tempfile
from pathlib import Path

def pole(p,sign,dt=.005):
    d=p*p
    lam=d+1.9+sign*sqrt(1.9**2+4*d)
    z=sqrt(abs(lam))
    def rhs(y):
        a,b,c,e=y
        return (c,e,2*e-(d-.2)*a,-2*c-d*b)
    def advance(y):
        def add(v,k):
            return [i+k*j for i,j in zip(y,v)]
        r=rhs(y);s=rhs(add(r,dt/2));t=rhs(add(s,dt/2));u=rhs(add(t,dt))
        return add([i+2*j+2*k+l for i,j,k,l in zip(r,s,t,u)],dt/6)
    if lam<0:
        b=-2*z/(d-lam)
        y=[1,b,z,z*b]
        for _ in range(round(20/dt)):y=advance(y)
        fit=log(y[0])/20
    else:
        y=[1,0,0,2*lam/(d-lam)]
        m=0
        while y[0]>0 and m*dt<100:
            prev=y[0]
            y=advance(y)
            m+=1
        assert y[0]<=0
        fit=pi/(2*dt*(m-1+prev/(prev-y[0])))
    assert abs(fit-z)<1e-6
    return dict(p=p,branch=sign,kind='growth' if lam<0 else 'frequency',prediction=z,measured=fit)
source=r"""
#include <complex>
#include <vector>
#include <cmath>
#include <iostream>
#include <iomanip>
using namespace std;
using C=complex<double>;
struct State {C x,v;};
int main(){
  int n,beams;
  double eps,u;
  const double pi=acos(-1.),w=sqrt(.8)/2;
  cout<<setprecision(16);
  while(cin>>n>>eps>>u>>beams){
    int size=n*n;
    double h=2*pi/n,dt=.5/n,D=u*u+w*w,z=sqrt(D+1.9-sqrt(3.61+4*D)),b=-2*z/(D-z*z);
    vector<State> f(size),r(size),s(size),t(size),q(size),tmp(size);
    vector<C> angle(n);
    struct Neighbors{int a,b,c,d,e,f,g,h;};
    vector<Neighbors> list(size);
    for(int j=0;j<n;j++)for(int i=0;i<n;i++){
      int l=j*n+i;
      angle[j]=polar(1.,-2*h*j);
      auto x=[&](int m){return j*n+(i+m+n)%n;};
      auto y=[&](int m){return ((j+m+n)%n)*n+i;};
      list[l]={x(-2),x(-1),x(1),x(2),y(-2),y(-1),y(1),y(2)};
      C p=1.,v=0.;
      for(int k=0;k<beams;k++){
        double a=h*(j+(1-2*k)*i);
        p+=eps*C(cos(a),b*sin(a));
        v+=eps*z*C(sin(a),-b*cos(a));
      }
      f[l]={p,v+C(0.,1.)*p};
    }
    auto rhs=[&](const vector<State>& a,vector<State>& d){
      for(int i=0;i<size;i++){
        auto m=list[i];C p=a[i].x;
        C lap=(u*u*(16.*(a[m.b].x+a[m.c].x)-a[m.a].x-a[m.d].x-30.*p)
          +w*w*(16.*(a[m.f].x+a[m.g].x)-a[m.e].x-a[m.h].x-30.*p))/(12*h*h);
        d[i]={a[i].v,lap-(1.-.1*log(norm(p)))*p};
      }
    };
    auto shift=[&](const vector<State>& d,double a){
      for(int i=0;i<size;i++)tmp[i]={f[i].x+a*d[i].x,f[i].v+a*d[i].v};
    };
    for(int step=0;step<=32*n;step++){
      if(step%(n/2)==0){
        C plus=0.;double charge=0.;
        for(int i=0;i<size;i++){
          auto m=list[i];
          C dx=u*(8.*(f[m.c].x-f[m.b].x)+f[m.a].x-f[m.d].x)/(12*h);
          plus+=norm(dx)*angle[i/n];
          charge+=imag(conj(f[i].x)*f[i].v);
        }
        cout<<real(plus)/size<<" "<<imag(plus)/size<<" "<<charge/size<<"\n";
      }
      if(step==32*n)break;
      rhs(f,r);shift(r,dt/2);rhs(tmp,s);shift(s,dt/2);rhs(tmp,t);shift(t,dt);rhs(tmp,q);
      for(int i=0;i<size;i++){
        f[i].x+=dt/6*(r[i].x+2.*(s[i].x+t[i].x)+q[i].x);
        f[i].v+=dt/6*(r[i].v+2.*(s[i].v+t[i].v)+q[i].v);
      }
    }
  }
}
"""
def run():
    from cmath import phase
    tests=[(24,.001,1,2),(48,.001,1,2),(96,.001,1,2),(48,.002,1,2),
           (48,.004,1,2),(48,.01,1,2),(48,.001,1,1),(48,.001,1.18,2)]
    with tempfile.TemporaryDirectory() as directory:
        exe=str(Path(directory)/'sim')
        subprocess.run(['c++','-std=c++17','-O3','-x','c++','-','-o',exe],input=source,text=True,check=True)
        data=subprocess.check_output([exe],input=''.join('%d %.12g %.12g %d\n'%x for x in tests),text=True)
    rows=iter(data.splitlines()); results=[]
    for n,eps,u,beams in tests:
        w=sqrt(.8)/2
        d=u*u+w*w
        z=sqrt(d+1.9-sqrt(3.61+4*d))
        beta=-2*z/(d-z*z)
        trace=[];charge=[]
        for i in range(65):
            a,b,c=map(float,next(rows).split())
            trace.append(complex(a,b))
            charge.append(c)
        fit=None
        if beams==2:
            phases=[0]
            for x,y in zip(trace,trace[1:]):phases.append(phases[-1]-phase(y/x))
            fit=sum((i-32)*v for i,v in enumerate(phases))*4/sum((i-32)**2 for i in range(65))
            assert abs(fit-2*z)<.002
        amp=sum(map(abs,trace))/len(trace)
        if beams==1:assert amp<1.e-17
        else: assert abs(amp/eps**2-u*u*(1-beta*beta)/2)<3.e-5
        results.append(dict(n=n,epsilon=eps,u=u,beams=beams,wavenumber=2*w,omega_prediction=2*z if beams==2 else None,
                omega=fit,mean_abs=amp,scaled=amp/eps**2,scaled_prediction=u*u*(1-beta*beta)/2 if beams==2 else 0,
                charge_drift=max(abs(c/charge[0]-1) for c in charge)))
    return results
if __name__=='__main__':
    output=dict(linear=[pole(p,s) for p in [.3,.5,1,3] for s in [-1,1]],nonlinear=run())
    Path('results.json').write_text(json.dumps(output,indent=2)+'\n')
    print(output)
