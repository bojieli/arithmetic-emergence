"""Finite-time launches of Gaussian rotors on a magnetic lattice."""
from pathlib import Path
import math,subprocess,tempfile,os,json
src=r"""
#include <cmath>
#include <complex>
#include <vector>
#include <iostream>
#include <iomanip>
using namespace std;
using C=complex<double>;
void solve(int m,int r,double v,int axial=false,int div=6,int L=16,int off=0){
    double pi=acos(-1.),h=1./m,dt=h/div,a=.1,B=off?0:pi*r/6,B0=off==2?pi*r/6:B,b=.5*(a+hypot(a,B0)),
           compact=pow(2*m*m*sin(pi*r/(12.*m*m)),2),
           om=sqrt(1+compact+2*b+a),g=1/sqrt(1-v*v),q=g*v*om,
           mass=1+compact+(axial?2*b:a),ax= axial?a:b;
    int c=L*m,n=2*c+1,M=axial?n:n*n,lo=axial?1:n+1,hi=M-lo,steps=6*m*div;
    vector<C> u(M),old(M),next(M),link(n);
    for(int i=0;i<n;i++)link[i]=polar(1.,B*(i-c)*h*h);
    auto step=[&](int t){
        for(int i=1;i<n-1;i++){
            for(int j=axial?0:1;j<(axial?1:n-1);j++){
                int l=axial?i:i*n+j;
                double x=(i-c)*h,y=axial?0:(j-c)*h;
                if(t==-1){
                    u[l]=exp(C(-ax*(g*g*x*x+y*y)/2,-q*x-.5*B0*x*y));
                    old[l]=C(ax*g*g*v*x,g*om)*u[l];continue;
                }
                C lap=axial?(u[l-1]+u[l+1]-2.*u[l]):(u[l-n]+u[l+n]+link[i]*u[l+1]+conj(link[i])*u[l-1]-4.*u[l]);
                C acc=lap*double(m*m)-(mass-a*log(max(norm(u[l]),1e-120)))*u[l];
                if(t==0)old[l]=u[l]-dt*old[l]+.5*dt*dt*acc;
                else next[l]=2.*u[l]-old[l]+dt*dt*acc;
            }
        }
    };
    step(-1);step(0);
    double phase=0,prev=0;
    for(int t=0;t<=steps;t++){
        step(1);
        if(t%(m*div/2)==0){
            double Q=0,X=0,Y=0,H=0,Px=0,Py=0,S=0,Xi=0,Yi=0,R2=0,Ex=0,Ey=0;
            for(int i=1;i<n-1;i++)for(int j=axial?0:1;j<(axial?1:n-1);j++){
                int l=axial?i:i*n+j;
                double x=(i-c)*h,y=axial?0:(j-c)*h;
                C p=(next[l]-old[l])/(2*dt),dx=(u[l+(axial?1:n)]-u[l-(axial?1:n)])*(.5*m);
                C dy=axial?C(0):(link[i]*u[l+1]-conj(link[i])*u[l-1])*(.5*m);
                double z=norm(u[l]),charge=imag(conj(u[l])*p);
                Q+=charge;X+=x*charge;Y+=y*charge;S+=z;Xi+=z*x;Yi+=z*y;R2+=z*(x*x+y*y);
                Px-=real(conj(p)*dx);Py-=real(conj(p)*dy);
                double grad=norm(u[l+(axial?1:n)]-u[l])+norm(u[l-(axial?1:n)]-u[l]);
                if(!axial)grad+=norm(link[i]*u[l+1]-u[l])+norm(conj(link[i])*u[l-1]-u[l]);
                double de=.5*(norm(p)+.5*grad*m*m+(mass+a-a*log(max(z,1e-120)))*z);H+=de;Ex+=x*de;Ey+=y*de;
            }
            X/=Q;Y/=Q;Xi/=S;Yi/=S;
            double at=0;
            if(axial||v==0){
                C s=0;
                for(int i=1;i<n-1;i++)s+=u[axial?i:i*n+c]*abs(u[axial?i:i*n+c])*polar(1.,q*((i-c)*h-X));
                at=arg(s);
                if(t)phase+=remainder(at-prev,2*pi);
                prev=at;
            }
            cout<<m<<" "<<r<<" "<<v<<" "<<axial<<" "<<div<<" "<<L<<" "<<off<<" "<<B<<" "<<b<<" "<<om<<" "<<t*dt<<" "<<X<<" "<<Y<<" "<<Xi<<" "<<Yi<<" "<<sqrt(R2/S-Xi*Xi-Yi*Yi)<<" "<<H<<" "<<Q<<" "<<Px<<" "<<Py<<" "<<phase<<" "<<Ex/H<<" "<<Ey/H<<"\n";
        }
        old.swap(u);u.swap(next);
    }
}
int main(){
    cout<<setprecision(16);
    for(int m:{2,4,8}){
        for(int r=-5;r<=5;r++)solve(m,r,.4);
        solve(m,1,-.4);solve(m,1,.4,false,6,16,2);
        solve(m,1,0);
    }
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'orbit'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True).splitlines()
fields='m r v axial div L off B beta omega t X Y Xi Yi radius H Q Px Py phase Ex Ey'.split()
obs=[dict(zip(fields,map(float,line.split()))) for line in raw]
import random
rng=random.Random(643)
def read(t,suffix='E',noise=0):
    def err():return complex(rng.gauss(0,noise),rng.gauss(0,noise)) if noise else 0
    c=[complex(z['X'],z['Y'])+err() for z in t]
    e=[(complex(z['Ex'],z['Ey']) if suffix=='E' else complex(z['Xi'],z['Yi']))+err() for z in t]
    # Simpson over two adjacent three-unit windows
    def integral(i):return sum(c[i+j]*w for j,w in enumerate([1,4,2,4,2,4,1]))/6
    a=-1j*(integral(6)-integral(0))
    if abs(a)<.05:return None
    return (((e[12]-2*e[6]+e[0])/a).real*t[0]['H']/t[0]['Q'])*6/math.pi
rows=[]
for i in range(0,len(obs),13):
    t=obs[i:i+13];z=t[0];r=0 if z['off'] else z['r']
    fit=read(t);proxy=read(t,'I')
    scores=[]
    if z['v']:
        for sd in (.001,.01,.05):
            scores.append(sum(round(read(t,noise=sd))==r for j in range(500)))
    rows.append(dict(m=z['m'],target=r,v=z['v'],off=z['off'],fit=fit,proxy=proxy,scores=scores,trace=t))
    print(z['m'],r,z['v'],fit,proxy,scores,flush=True)
Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
