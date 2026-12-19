"""Run with Python 3 and a C++17 compiler. No external libraries."""
import json,subprocess,tempfile
from pathlib import Path
code=r'''
#include <iostream>
#include <iomanip>
#include <cmath>
#include <complex>
#include <vector>
using namespace std;
using C=complex<double>;
struct Pair {C q,p;};
double v=.4,g=1/sqrt(1-v*v),pi=acos(-1.);
int n,sg;
double h,dt,phase,flux;
using Vec=vector<Pair>;
Pair sol(double x,double t,int k){
    double u=k*v,r=g*(x-u*(t-20)),s=g*(t-20-u*x),w=k==1?2:2*sg;
    C q=exp(C(-.5*r*r,w*s+(k==1?0:phase)));
    return {q,q*C(g*u*r,w*g)};
}
Pair exact(double x,double t){
    auto a=sol(x,t,1);
    if(sg==0)return a;
    auto b=sol(x,t,-1);
    return {a.q+b.q,a.p+b.p};
}
double lg(double r){return r>0?log(r):0;}
C lap(const Vec& a,int i){
    return (16.*(a[i+1].q+a[i-1].q)-30.*a[i].q-a[i-2].q-a[i+2].q)/(12*h*h);
}
void stage(Vec& a,Vec& b,Vec& c,Vec& d,double f,double l,bool first){
    for(int i=2;i<=n-2;i++){
        C q=b[i].q,p=b[i].p,r=lap(b,i)+(lg(norm(q))-3)*q;
        if(first)d[i]=a[i];
        d[i].q+=l*p;d[i].p+=l*r;
        c[i]={a[i].q+f*p,a[i].p+f*r};
    }
}
void readout(const Vec& a,double t){
    double E=0,Q=0,cen=0,qr=0,er=0,dd=0,mm=0,den=0,amp=0,absx=0;
    for(int i=2;i<=n-2;i++){
        double x=(i-n/2)*h,r=norm(a[i].q);
        C q=a[i].q,p=a[i].p;
        double U=norm(p)+(4-lg(r))*r;
        double e=U-real(conj(q)*lap(a,i));
        double loc=U+norm((8.*(a[i+1].q-a[i-1].q)-a[i+2].q+a[i-2].q)/(12*h));
        double z=imag(conj(q)*p);
        auto ref=exact(x,t);
        E+=e;Q+=z;
        qr+=(x>0?1:x<0?0:.5)*z;
        er+=(x>0?1:x<0?0:.5)*loc;
        double win=abs(i-n/2)-round(3/h);
        cen+=(win<0?1:win==0?.5:0)*loc;
        absx+=abs(x)*loc;
        dd+=norm(q-ref.q);mm+=pow(abs(q)-abs(ref.q),2);
        den+=r; amp=max(amp,abs(q));
    }
    double sc=h/sqrt(pi);
    cout<<sg<<" "<<phase<<" "<<h<<" "<<t<<" "<<E*sc<<" "<<Q*sc<<" "<<qr*sc<<" "<<er/E<<" "<<cen/E<<" "<<absx/E<<" "<<sqrt(dd*h/sqrt(pi)/(sg?2:1))<<" "<<sqrt(mm*h/sqrt(pi)/(sg?2:1))<<" "<<amp<<" "<<den*sc<<" "<<flux<<"\n";
}
int main(){
    cout<<setprecision(15);
    for(double step:{.1,.05,.025}){
        h=step;dt=.4*h;n=lround(112/h);
        for(auto par:vector<pair<int,double>>{{0,0},{1,0},{1,pi/2},{1,pi},{-1,0},{-1,pi/2},{-1,pi}}){
            sg=par.first;phase=par.second;
            Vec a(n+1),b(n+1),c(n+1),d(n+1);
            for(int i=2;i<=n-2;i++)a[i]=exact((i-n/2)*h,0);
            int count=lround(40/dt);
            flux=0;
            double last=0;
            for(int m=0;m<=count;m++){
                int j=n/2;
                C dx=(8.*(a[j+1].q-a[j-1].q)-a[j+2].q+a[j-2].q)/(12*h);
                double cur=-imag(conj(a[j].q)*dx)/sqrt(pi);
                if(m)flux+=dt*.5*(last+cur);
                last=cur;
                if(m%lround(2/dt)==0)readout(a,m*dt);
                if(m==count)break;
                stage(a,a,b,d,dt*.5,dt/6,true);
                stage(a,b,c,d,dt*.5,dt/3,false);
                stage(a,c,b,d,dt,dt/3,false);
                stage(a,b,c,d,0,dt/6,false);
                a.swap(d);
            }
        }
    }
}
'''
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'solve'
    subprocess.run(['c++','-std=c++17','-O3','-x','c++','-','-o',str(exe)],input=code,text=True,check=True)
    raw=subprocess.check_output([str(exe)],text=True)
keys='sign phase h t E Q Qright Eright_frac Ecenter_frac Emean_abs_x field_error modulus_error peak field_norm2 net_inflow'.split()
rows=[dict(zip(keys,map(float,s.split()))) for s in raw.splitlines()]
assert len(rows)==441
out=[]
for k in range(0,len(rows),21):
    run=rows[k:k+21]
    end=run[-1]
    err=max(abs(i['E']/run[0]['E']-1) for i in run)
    dq=max(abs(i['Q']-run[0]['Q']) for i in run)
    residual=max(abs(s['Qright']-run[0]['Qright']-s['net_inflow']) for s in run)
    out.append(dict(max_flux_discrepancy=residual,energy_relative_drift=err,charge_absolute_drift=dq,samples=run))
    print(*(round(end[j],7) for j in ('h','sign','phase','Qright','Eright_frac','Ecenter_frac','Emean_abs_x','field_error','modulus_error','peak')),f'{err:.2e}',f'{dq:.2e}')
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
