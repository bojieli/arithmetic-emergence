"""Fixed Gaussian estimator, new fourth-order stencil and independent integrator."""
from pathlib import Path
from math import sin,log,sqrt,pi
import tempfile,subprocess,os,json,statistics
src=r"""
#include <cmath>
#include <iostream>
#include <iomanip>
#include <complex>
#include <vector>
using namespace std;
using C=complex<double>;
void solve(int m,int l,double v,double A,int div){
    double h=1./m,alpha=.1,g=1/sqrt(1-v*v),pi=acos(-1.),dt=h/div;
    double C0=1.3+pow(2*m*m*sin(pi*l/(12*m*m)),2);
    double W=sqrt(C0-alpha*log(A*A)),F=g*W,q=F*v;
    int c=24*m,N=2*c+1;
    vector<C> x(N),p(N);
    for(int j=2;j<N-2;j++){
        double d=(j-c)*h+4*v;
        x[j]=A*exp(C(-alpha*g*g*d*d/2,-q*d));
        p[j]=C(alpha*g*g*v*d,F)*x[j];
    }
    auto kick=[&](double t){
        for(int j=2;j<N-2;j++){
            C lap=(-x[j-2]+16.*x[j-1]-30.*x[j]+16.*x[j+1]-x[j+2])*(m*m/12.);
            p[j]+=t*(lap-(C0-alpha-alpha*log(max(norm(x[j]),1e-110)))*x[j]);
        }
    };
    auto drift=[&](double t){for(int j=2;j<N-2;j++)x[j]+=t*p[j];};
    auto energy=[&](){
        double E=0;
        for(int j=1;j<N-1;j++){
            double s=norm(x[j]);
            E+=norm(p[j])+m*m*(norm(x[j+1]-x[j])+norm(x[j-1]-2.*x[j]+x[j+1])/12)+(C0-alpha*log(max(1e-110,s)))*s;
        }
        return .5*E*h*sqrt(alpha/pi);
    };
    double w1=1/(2-cbrt(2.)),w0=1-2*w1;
    double jinit=0,X=0,Xmid=0,Sprev=0,phase=0,phmid=0,local=0,k=0,f=0,Q=0,cur=0,naive=0,shortq=0,E0=energy();
    int total=8*m*div;
    // Fourth-order, time-symmetric composition of three leapfrog steps.
    for(int i=0;i<=total;i++){
        if(i==0||i>=total/2&&i%(div/4)==0){
            double mass=0,position=0,j1=0,j2=0;
            C corr=0;
            for(int j=2;j<N-2;j++){
                double a=imag(conj(x[j])*p[j]);
                mass+=a;
                position+=(j-c)*h*a;
                corr+=x[j+1]*conj(x[j]);
                j2-=imag(x[j+2]*conj(x[j]));
            }
            X=position/mass;j1=-imag(corr);
            double J=m*(4*j1/3.-j2/6.)/mass;
            if(i==0)jinit=J;
            if(i>=total/2){
                C s=0;
                for(int j=2;j<N-2;j++)s+=x[j]*abs(x[j])*polar(1.,-arg(corr)*(j-c-X/h));
                if(i>total/2)phase+=remainder(arg(s)-Sprev,2*pi);
                Sprev=arg(s);
            }
            if(i==total/2){
                Xmid=X;cur=J;naive=m*j1/mass;
                Q=mass*h*sqrt(alpha/pi);
                local=abs(x[c]);
                shortq=2*arg(x[c]*conj(x[c+m/2]));k=arg(x[c-m/2]*conj(x[c+m/2]));
            }
        }
        if(i==15*total/32)f=arg(x[c]);
        if(i==17*total/32)f=2*remainder(arg(x[c])-f,2*pi);
        if(i==total)break;
        kick(dt*w1/2);drift(dt*w1);kick(dt*(w1+w0)/2);drift(dt*w0);
        kick(dt*(w1+w0)/2);drift(dt*w1);kick(dt*w1/2);
    }
    cout<<m<<" "<<l<<" "<<v<<" "<<A<<" "<<div<<" "<<local<<" "<<k<<" "<<f<<" "<<Xmid<<" "<<(X-Xmid)/4<<" "<<phase/4<<" "<<cur<<" "<<naive<<" "<<Q<<" "<<energy()<<" "<<E0<<" "<<shortq<<" "<<jinit<<"\n";
}
int main(){
    cout<<setprecision(17);
    for(int m:{2,4,8,16})for(int l:{0,1,-2,3,5})for(double v:{-.6,.2,.8})for(double A:{.5,1.,1.5}){
        solve(m,l,v,A,24);
        if(m==16&&A==1.)solve(m,l,v,A,48);
    }
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'motion'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True).splitlines()
fields='m r v A div peak q f X V phase J J1 Q E E0 shortq J0'.split()
items=[dict(zip(fields,map(float,line.split()))) for line in raw]
for d in items:
    m,r,v,A=[d[k] for k in 'mrvA']
    C=1.3+(2*m*m*sin(pi*r/(12*m*m)))**2
    gamma=1/sqrt(1-v*v)
    rest=sqrt(C-.1*log(A*A))
    q0=gamma*v*rest
    def predict(amp,q):
        w=sqrt(C-.1*log(amp*amp));F=sqrt(q*q+w*w)
        return dict(V=q/F,phase=w*w/F,E=amp*amp*F/w*(w*w+.05),Q=amp*amp*w,J=q/F)
    numerical=predict(d['peak'],d['q'])
    unwrapped=d['q']+2*pi*round((d['shortq']-d['q'])/(2*pi))
    alt=predict(d['peak'],unwrapped)
    d['unwrapped']=unwrapped
    d['alt_errors']={k:abs(z-d[k])/(1 if k in ('V','J') else abs(d[k])) for k,z in alt.items()}
    exact=predict(A,q0)
    failures={k:abs(z-d[k])/(1 if k in ('V','J') else abs(d[k])) for k,z in numerical.items()}
    d.update(q0=q0,alias=abs(q0)>pi,forecast=numerical,errors=failures,
        true_V_bias=abs(d['V']-v),true_J_bias=abs(d['J']-v),true_E_bias=abs(d['E']/exact['E']-1),
        sensor_E_bias=abs(numerical['E']/exact['E']-1),naive_bias=abs(d['J1']-v),
        J0_theory=sum(weight*ell*sin(ell*q0/m)*m*__import__('math').exp(-.1*(gamma*ell/m)**2/4)/(gamma*rest) for ell,weight in ((1,4/3),(2,-1/12))))
print('count',len(items),'maxE',max(abs(x['E0']/x['E']-1) for x in items),'J0',max(abs(x['J0_theory']-x['J0']) for x in items))
for m in [2,4,8,16]:
    g=[x for x in items if x['div']==24 and x['m']==m]
    z=[x for x in g if not x['alias']]
    print(m,[(k,statistics.median(x['errors'][k] for x in g),max(x['errors'][k] for x in z),max(x['errors'][k] for x in g)) for k in ('V','phase','E','Q','J')])
    print('extra',m,sum(x['q']!=x['unwrapped'] for x in g),[max(e['alt_errors'][k] for e in g) for k in ('V','phase','E','Q','J')])
    print('bias unaliased',[(k,max(x[k] for x in z)) for k in ('true_V_bias','true_J_bias','true_E_bias','sensor_E_bias','naive_bias')])
print('step',max(abs(a[k]-b[k]) for a,b in zip(items,items[1:]) if b['div']==48 for k in ('V','phase','E','Q','J')))
assert len(items)==195 and len(g)==45 and len(z)==42
assert max(abs(x['E0']/x['E']-1) for x in items)<1.3e-7
assert max(abs(x['J0_theory']-x['J0']) for x in items)<1e-12
assert max(abs(a[k]-b[k]) for a,b in zip(items,items[1:]) if b['div']==48 for k in ('V','phase','E','Q','J'))<1.7e-8
Path(__file__).with_name('results.json').write_text(json.dumps(items,indent=2)+'\n')
