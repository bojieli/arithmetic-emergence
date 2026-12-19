"""Fixed DNLS, W flows. Read two-sided oscillation and drift by density projection."""
from pathlib import Path
from math import sin,cos,sqrt,tau
import json,tempfile,subprocess,os
src=r"""
#include <iostream>
#include <iomanip>
#include <cmath>
#include <array>
#include <complex>
using namespace std;
constexpr int N=192;
constexpr double pi=3.14159265358979323846;
using C=complex<double>;
struct State{array<double,N> u,v;};
void measure(int m,int j,bool transverse,double dt){
    double q=j*pi/6,k=2*pi*m/N;
    double c=transverse?1.:cos(q),s=transverse?0.:sin(q);
    State z{},a,b,d,e,t;
    array<C,N> proj;
    for(int i=0;i<N;i++){
        z.u[i]=cos(k*i);
        proj[i]=polar(2./N,-k*i);
    }
    auto deriv=[&](const State &x, State &y){
        for(int i=0;i<N;i++){
            const int l=i?i-1:N-1, r=(i+1)%N;
            y.u[i]=-c*(x.v[l]+x.v[r]-2*x.v[i])-s*(x.u[r]-x.u[l]);
            y.v[i]= c*(x.u[l]+x.u[r]-2*x.u[i])-s*(x.v[r]-x.v[l])-2*x.u[i];
        }
    };
    auto stage=[&](const State &y,double h){
        for(int i=0;i<N;i++){
           t.u[i]=z.u[i]+h*y.u[i];
           t.v[i]=z.v[i]+h*y.v[i];
        }
    };
    C lastU(1),lastV(0);
    double total=0,previous=0,first=0;
    int count=0;
    for(int l=1;l*dt<600;l++){
        deriv(z,a);stage(a,dt/2);deriv(t,b);stage(b,dt/2);deriv(t,d);stage(d,dt);deriv(t,e);
        C U(0),V(0);
        for(int i=0;i<N;i++){
            z.u[i]+=dt/6*(a.u[i]+2*b.u[i]+2*d.u[i]+e.u[i]);
            z.v[i]+=dt/6*(a.v[i]+2*b.v[i]+2*d.v[i]+e.v[i]);
            U+=proj[i]*z.u[i];
            V+=proj[i]*z.v[i];
        }
        double cross=real(U*conj(V));
        total-=arg(U*conj(lastU)+V*conj(lastV));
        lastU=U;lastV=V;
        if(previous<0 && cross>=0){
            double when=dt*(l-1+previous/(previous-cross));
            if(++count==1)first=when;
            if(count==5){
                cout<<" "<<4*pi/(when-first)<<" "<<total/(dt*l);
                return;
            }
        }
        previous=cross;
    }
    throw 1;
}
int main(){
    cout<<setprecision(16);
    for(int j:{0,1,-1,2,-2})for(bool transverse:{false,true}) for(int m:{1,2,6,24,48}){
        cout<<j<<" "<<transverse<<" "<<m;
        for(double dt:{.02,.01}) measure(m,j,transverse,dt);
        cout<<"\n";
    }
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'clocks'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True).splitlines()
rows=[]
base={}
for rec in raw:
    j,tr,m,f0,d0,f,d=map(float,rec.split())
    q=j*tau/12
    k=m*tau/192
    c=1 if tr else cos(q)
    K=4*c*sin(k/2)**2
    exact=sqrt(K*(K+2))
    D=0 if tr else 2*sin(q)*sin(k)
    if j==0:base[tr,m]=f
    ratio=f/base[tr,m]
    rows.append(dict(q_over_pi=j/6,direction='transverse' if tr else 'along',wavelength=192/m,omega_dt020=f0,omega_dt010=f,drift_dt020=d0,drift_dt010=d,exact_frequency=exact,exact_drift=D,relative_rate=ratio,acoustic_prediction=sqrt(c),relative_error=ratio/sqrt(c)-1))
    if j in (1,2) and not tr:print(j,192/m,ratio,sqrt(c),ratio/sqrt(c)-1,d)
assert len(rows)==50
for dt in ('020','010'):
    print(dt,max(abs(r['omega_dt'+dt]/r['exact_frequency']-1) for r in rows),max(abs(r['drift_dt'+dt]-r['exact_drift']) for r in rows))
assert all(abs(r['omega_dt010']/r['exact_frequency']-1)<1e-5 and abs(r['drift_dt010']-r['exact_drift'])<1e-6 for r in rows)
assert all(r['relative_rate']==1 for r in rows if r['direction']=='transverse')
for r in rows:
    opp=next(x for x in rows if x['direction']==r['direction'] and x['wavelength']==r['wavelength'] and x['q_over_pi']==-r['q_over_pi'])
    assert abs(r['relative_rate']-opp['relative_rate'])<1e-11
    assert abs(r['drift_dt010']+opp['drift_dt010'])<1e-11
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
