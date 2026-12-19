"""Boosting prepared Gaussian clocks on a resting base, including a cutoff sequence."""
from pathlib import Path
from math import sqrt,pi
import os,tempfile,subprocess,json
src=r"""
#include <vector>
#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
using namespace std;
using C=complex<double>;
using F=vector<C>;
void test(int m,int r,double v,int div){
    bool corrected=div<0;div=abs(div);double h=1./m,pi=acos(-1.),ga=1/sqrt(1-v*v),dt=h/div;
    const int n=72*m+1;
    double a=.1,om=sqrt(1+3*a+pow(2*m*m*sin(pi*r/(12*m*m)),2));
    double q=h*ga*v*om;
    F x(n),p(n),y(n),z(n),u(n),w(n),S(n),T(n);
    auto rhs=[&](const F& f,int i){
        return (f[i-1]+f[i+1]-2.*f[i])*(1./(h*h))-(om*om-a-a*log(max(1e-110,norm(f[i]))))*f[i];
    };
    double omLab=corrected?sqrt(om*om+4*sin(q/2)*sin(q/2)/(h*h)):om*ga;
    double packetv=corrected?sin(q)/(h*omLab):v;
    for(int i=1;i<n-1;i++){
        double d=(i-n/2)*h;
        x[i]=exp(C(-a*ga*ga*d*d/2,-q*d/h));
        p[i]=C(a*ga*ga*packetv*d,omLab)*x[i];
    }
    auto energy=[&](){
        double e=0;
        for(int i=1;i<n;i++)e+=norm(p[i])+norm(x[i]-x[i-1])/(h*h)+(om*om-a*log(max(1e-110,norm(x[i]))))*norm(x[i]);
        return e;
    };
    double initial=energy(),phase=0,X0=0,prev=0,low=1,lowest=1,X=0,width=0;
    for(int j=0;j<=8*m*div;j++){
        if(j%(div/4)==0){
            C s=0;
            double M=0,M1=0,M2=0,intens=0;
            for(int i=1;i<n;i++){
                double l=(i-n/2)*h;
                double charge=imag(conj(x[i])*p[i]); M+=charge;M1+=l*charge;M2+=l*l*charge;
                s+=x[i]*conj(x[i-1]);intens+=norm(x[i]);
            }
            X=M1/M;
            width=sqrt(M2/M-X*X);
            double g=arg(s);low=min(low,abs(s)/intens);
            C A=0;
            for(int i=1;i<n;i++) A+=x[i]*abs(x[i])*polar(1.,-g*((i-n/2)-X/h));
            double t=arg(A);
            lowest=min(lowest,abs(A)/intens);
            if(j==0)X0=X;
            else phase+=remainder(t-prev,2*pi);
            prev=t;
        }
        if(j==8*m*div)break;
        y=x;z=p;
        for(int l=0;l<4;l++){
            const double b=(l==1||l==2)?2.:1.;
            for(int i=1;i<n-1;i++){
                C R=rhs(y,i);
                if(l==0){S[i]=z[i];T[i]=R;}
                else {S[i]+=b*z[i];T[i]+=b*R;}
                if(l<3){u[i]=x[i]+(l<2?.5:1.)*dt*z[i];w[i]=p[i]+(l<2?.5:1.)*dt*R;}
                else {x[i]+=dt/6*S[i];p[i]+=dt/6*T[i];}
            }
            swap(y,u);swap(z,w);
        }
    }
    cout<<m<<" "<<r<<" "<<v<<" "<<(corrected?-div:div)<<" "<<om<<" "<<q<<" "<<(X-X0)/8<<" "<<phase/8<<" "<<width<<" "<<low<<" "<<lowest<<" "<<energy()/initial-1<<"\n";
}
int main(){
    cout<<setprecision(16);
    for(int m:{2,4,8,16})for(int r:{0,1,3,6,int(round(3.6*m))}){
        for(double v:{0.,.6,.8})test(m,r,v,32);
        if(m<=4 || r>=7 || r==6)test(m,r,.8,64);
        if(r>=7)test(m,r,.8,-32);
    }
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'boost'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True).splitlines()
rows=[dict(zip('m r launch div omega q speed frequency width coherence phase_strength energy_change'.split(),map(float,line.split()))) for line in raw]
base={}
for e in rows:
    m,r=e['m'],e['r'];s=e['speed']
    if e['launch']==0:base[m,r]=e['frequency']
    R=e['frequency']/base[m,r]
    e.update(rate=R,reference=sqrt(1-s*s),error=R-sqrt(1-s*s),cutoff=r>6,
       moving_source=R/(1+s),moving_receiver=(1-s)/R)
    e['reciprocity_error']=abs(e['moving_source']-e['moving_receiver'])
for m in (2,4,8,16):
    a=[e for e in rows if e['m']==m and e['launch']==.8 and e['div']==32]
    print(m,max(abs(e['error']) for e in a[:-1]),max(e['reciprocity_error'] for e in a[:-1]),*(round(a[-1][key],6) for key in ['r','q','rate','speed','error','reciprocity_error','phase_strength','energy_change']))
assert len(rows)==78
assert min(x['phase_strength'] for x in rows)>.97
assert max(abs(x['energy_change']) for x in rows)<2.1e-5
assert max(abs(x['rate']-y['rate']) for x,y in zip(rows,rows[1:]) if y['div']==64)<2e-7
assert max(abs(x['error']) for x in rows if x['m']==16 and x['r']<7)<.0034
assert all(x['error']>.13 for x in rows if x['div']<0)
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
