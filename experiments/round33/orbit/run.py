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
            double Q=0,X=0,Y=0,H=0,Px=0,Py=0,S=0,Xi=0,Yi=0,R2=0;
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
                H+=.5*(norm(p)+.5*grad*m*m+(mass+a-a*log(max(z,1e-120)))*z);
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
            cout<<m<<" "<<r<<" "<<v<<" "<<axial<<" "<<div<<" "<<L<<" "<<off<<" "<<B<<" "<<b<<" "<<om<<" "<<t*dt<<" "<<X<<" "<<Y<<" "<<Xi<<" "<<Yi<<" "<<sqrt(R2/S-Xi*Xi-Yi*Yi)<<" "<<H<<" "<<Q<<" "<<Px<<" "<<Py<<" "<<phase<<"\n";
        }
        old.swap(u);u.swap(next);
    }
}
int main(){
    cout<<setprecision(16);
    for(int m:{2,4,8}){
        for(int r:{0,1,-1,2}){
            solve(m,r,.4);
            solve(m,r,0);
            solve(m,r,.4,true);
            solve(m,r,0,true);
        }
        solve(m,1,-.4);
        solve(m,1,.4,false,6,16,true);
    }
    solve(8,1,.4,false,6,16,2);
    solve(8,1,.4,false,12);
    solve(4,1,.4,false,6,20);
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'orbit'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True).splitlines()
fields='m r v axial div L off B beta omega t X Y Xi Yi radius H Q Px Py phase'.split()
obs=[dict(zip(fields,map(float,line.split()))) for line in raw]
assert len(obs)==57*13
runs=[]
for i in range(0,len(obs),13):
    d=obs[i:i+13];a=d[0];b=d[-1]
    def residual(t):
        dx=(t['Px']-a['Px'])/a['Q']-a['B']*t['Y']
        dy=(t['Py']-a['Py'])/a['Q']+a['B']*t['X']
        return math.hypot(dx,dy)
    rec=dict(drift=max(abs(t['H']/a['H']-1) for t in d),charge=max(abs(t['Q']/a['Q']-1) for t in d),
        momentum_balance=max(map(residual,d)) if not a['axial'] else None,trace=d)
    if a['axial'] or a['v']==0:rec['clock_ratio']=b['phase']/(6*a['omega'])
    runs.append(rec)
    if b['r'] in (0,1,2) and b['v']>=0 and (b['v'] or not b['axial']):print(*(round(b[k],6) for k in ('m','r','v','axial','div','L','off','X','Y','Xi','Yi','radius')),*(round(rec.get(k) or 0.,7) for k in ('momentum_balance','clock_ratio','drift')))
print('charge',max(x['charge'] for x in runs))
def find(m=8,r=1,v=.4,axial=0,div=6,L=16,off=0):
    return next(rec for rec in runs if [rec['trace'][0][k] for k in ('m','r','v','axial','div','L','off')]==[m,r,v,axial,div,L,off])
def diff(a,b):
    return math.dist([a['trace'][-1][k] for k in 'XY'],[b['trace'][-1][k] for k in 'XY'])
print('step',diff(find(),find(div=12)),'box',diff(find(m=4),find(m=4,L=20)))
for m in (2,4,8):
    a=find(m)['trace'][-1]
    b=find(m,r=-1)['trace'][-1]
    c=find(m,v=-.4)['trace'][-1]
    assert abs(a['X']-b['X'])+abs(a['Y']+b['Y'])+abs(a['Y']+c['Y'])<1e-11
assert find()['momentum_balance']<.0035
assert max(x['charge'] for x in runs)<1e-12
assert diff(find(),find(div=12))<.0003
assert diff(find(m=4),find(m=4,L=20))<1e-8
Path(__file__).with_name('results.json').write_text(json.dumps(runs,indent=2)+'\n')
