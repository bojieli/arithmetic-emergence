from math import sqrt,pi,hypot,sin
def shape(m,v,k,y=None,amp=1.):
    B=pi/6;a=.1;s=1-v*v;M=1+(2*m*m*sin(pi/(12*m*m)))**2+a-.1*math.log(amp**2)
    b=(a+hypot(a,B))/2
    if y is None:
        F=sqrt((M+2*b)/s)
        return [b/s,b,B/2,0,v*F,F,0.]
    L=B/(s+y)
    A=(a+hypot(a,2*sqrt(s)*L))/(2*s)
    D=y*A;c=B-L
    e=-v*B/(D*(D-a+k)-L*y*c)
    F=sqrt((M+A+D)/(1-(v-L*y*e)**2+(D*D-a*D)*e*e))
    d=e*F;q=v*F-L*y*d
    err=D**2-a*D-c*c+v*v*L*L+2*k*D**2*d**2
    return [A,D,c,d,q,F,err/D]
def optimize(m,v,k,amp=1.):
    f=lambda y:shape(m,v,k,y,amp)[-1]
    ys=[j/1000 for j in range(100,1201)]
    neg=[y for y in ys if f(y)<=0]
    if neg:lo=max(neg);hi=lo+.001
    else:
        z=min(ys,key=f);lo=z-.001;hi=z+.001
    for _ in range(55):
        if neg:
            mid=(lo+hi)/2
            if f(mid)<0:lo=mid
            else:hi=mid
        else:
            p=(2*lo+hi)/3;q=(lo+2*hi)/3
            if f(p)<f(q):hi=q
            else:lo=p
    return shape(m,v,k,(lo+hi)/2,amp)

"""Density-locked pairs in opposite arithmetic harmonics, reflection sector."""
from pathlib import Path
import tempfile,subprocess,os,json,math
src=r"""
#include <vector>
#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
using namespace std;
using C=complex<double>;
void solve(int m,double coupling,double v,int T=12,int L=16,int div=6,int r=1){
    double A,D,shear,dy,qp,F,amp;int mode;cin>>mode>>A>>D>>shear>>dy>>qp>>F>>amp;
    const double h=1./m,dt=h/div,pi=acos(-1.),B=pi*r/6,a=.1,b=.5*(a+hypot(a,B)),
        M=1+pow(2*m*m*sin(pi*r/(12*m*m)),2)+a,om=sqrt(M+2*b),g=1/sqrt(1-v*v),q=qp;
    int c=m*L,n=2*c+1,N=n*n,steps=T*m*div;
    vector<C> u(N),old(N),z(N),link(n);
    for(int i=0;i<n;i++)link[i]=polar(1.,B*h*h*(i-c));
    for(int i=1;i<n-1;i++)for(int j=1;j<n-1;j++){
        double x=(i-c)*h,y=(j-c)*h;
        int k=i*n+j;
        u[k]=amp*exp(C(-(A*x*x+D*(y-dy)*(y-dy))/2,-q*x-shear*x*y));
        old[k]=C(A*x*v,F-(mode?v*(B-shear)*y:0))*u[k];
    }
    auto step=[&](bool first){
        for(int i=1;i<n-1;i++)for(int j=1;j<n-1;j++){
            int k=i*n+j,p=i*n+n-1-j;
            double s=norm(u[k]),sm=.5*(s+norm(u[p]));
            double F=M+(coupling-a)*log(max(s,1e-120))-coupling*log(max(sm,1e-120));
            C d=double(m*m)*(u[k+n]+u[k-n]+link[i]*u[k+1]+conj(link[i])*u[k-1]-4.*u[k])-F*u[k];
            if(first)old[k]=u[k]-dt*old[k]+.5*dt*dt*d;
            else z[k]=2.*u[k]-old[k]+dt*dt*d;
        }
    };
    step(true);
    double prev=0,phase=0,praw=0,araw=0;
    for(int t=0;t<=steps;t++){
        step(false);
        if(t%(m*div/2)==0){
            double Q=0,X=0,Y=0,S=0,Xi=0,Yi=0,R=0,H=0,over=0,mx=0;
            C amp=0,plain=0;
            for(int i=1;i<n-1;i++){
                double x=(i-c)*h;C line=0;
                for(int j=1;j<n-1;j++){
                    int k=i*n+j,p=i*n+n-1-j;double y=(j-c)*h;
                    C vel=(z[k]-old[k])/(2*dt);
                    double s=norm(u[k]),sm=.5*(s+norm(u[p])),charge=imag(conj(u[k])*vel);
                    Q+=charge;X+=charge*x;Y+=charge*y;S+=s;Xi+=s*x;Yi+=s*y;R+=s*(x*x+y*y);
                    mx=max(mx,s);
                    over+=sqrt(s*norm(u[p]));
                    line+=u[k]*u[p];
                    double grad=.5*m*m*(norm(u[k+n]-u[k])+norm(u[k-n]-u[k])+norm(link[i]*u[k+1]-u[k])+norm(conj(link[i])*u[k-1]-u[k]));
                    H+=norm(vel)+grad+s*(M+a+(coupling-a)*log(max(s,1e-120))-coupling*log(max(sm,1e-120)));
                }
                plain+=line; amp+=line*polar(1.,2*q*x);
            }
            X/=Q;Y/=Q;Xi/=S;Yi/=S;
            double angle=arg(amp*polar(1.,-2*q*X));
            if(t>0)phase+=.5*remainder(angle-prev,2*pi);
            prev=angle; if(t)araw+=.5*remainder(arg(plain)-praw,2*pi);praw=arg(plain);
            cout<<mode<<" "<<m<<" "<<coupling<<" "<<v<<" "<<T<<" "<<L<<" "<<div<<" "<<r<<" "<<om<<" "<<t*dt<<" "<<X<<" "<<Y<<" "<<Xi<<" "<<Yi<<" "<<sqrt(R/S-Xi*Xi-Yi*Yi)<<" "<<over/S<<" "<<abs(amp)/S<<" "<<mx<<" "<<Q<<" "<<H<<" "<<araw<<" "<<abs(plain)/S<<" "<<phase<<"\n";
        }
        old.swap(u);u.swap(z);
    }
}
int main(){
    cout<<setprecision(17);
    int m,T,L,div;double k,v;
    while(cin>>m>>k>>v>>T>>L>>div)solve(m,k,v,T,L,div);
}
"""
cases=[]
for v in (.1,.15,.17,.2,.4):
    for mode in (0,1):
        cases.append((4,16,v,48,26,6,mode))
for v in [.15,.4]:
    for mode in (0,1):
        cases.append((4,16,v,24,18,6,mode))
        cases.append((8,16,v,24,18,6,mode))
cases.extend([(4,16,.4,48,26,12,1),(4,16,.15,96,32,6,1),(4,16,.15,96,32,6,0)])
params=[(optimize if mode else shape)(m,v,k) for m,k,v,t,L,div,mode in cases]
amps=[1.]*len(cases)
for v in [.15,.4]:
    m=4;k=16
    def charge(p):
        A,D,c,d,q,F=p[:6]
        return pi*(F-v*(pi/6-c)*d)/sqrt(A*D)
    goal=charge(shape(m,v,k))
    amp=1.
    for _ in range(10):
        p=optimize(m,v,k,amp)
        amp=sqrt(goal/charge(p))
    cases.append((m,k,v,48,26,6,2))
    params.append(optimize(m,v,k,amp))
    amps.append(amp)
inp=''.join(' '.join(map(str,list(c)+p[:6]+[amp]))+'\n' for c,p,amp in zip(cases,params,amps))
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'pair'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True,input=inp).splitlines()
fields='mode m coupling v T L div r omega t X Y Xi Yi radius overlap coherence peak Q H rawphase rawamp phase'.split()
runs=[]
for line in raw:
    a=dict(zip(fields,map(float,line.split())))
    if a['t']==0:runs.append(dict(trace=[]))
    runs[-1]['trace'].append(a)
for r in runs:
    z=r['trace'];a=z[0];b=z[-1]
    v=b['X']/b['T']
    r.update(speed=v,late=(b['X']-z[len(z)//2]['X'])*2/b['T'],phase_rate=b['phase']/b['T']/b['omega'],nominal_sr=math.sqrt(1-v*v),
          min_overlap=min(x['overlap'] for x in z),min_coherence=min(x['coherence'] for x in z),max_sep=2*max(abs(x['Y']) for x in z),
          energy_drift=max(abs(x['H']/a['H']-1) for x in z),charge_drift=max(abs(x['Q']/a['Q']-1) for x in z),max_peak=max(x['peak'] for x in z))
    r['min_unadjusted']=min(x['rawamp'] for x in z)
    r['unadjusted_rate']=b['rawphase']/(b['T']*b['omega'])
    r['maxX']=max(x['X'] for x in z)
    r['maxTime']=max(z,key=lambda x:x['X'])['t']
    r['path_clock']=sum(math.sqrt(1-((x['X']-y['X'])/.5)**2) for x,y in zip(z,z[1:]))/(len(z)-1)
    j=runs.index(r)
    r.update(amplitude=amps[j],params=params[j],vmean=b['X']/b['T'],min_Xstep=min(y['X']-x['X'] for x,y in zip(z,z[1:])),width0=a['radius'])
    print(j, *(round(b[k],5) for k in ['v','mode','X','radius']),*(round(r[k],5) for k in ['late','maxX','maxTime','min_coherence','vmean','min_Xstep','width0']),round(a['Q']/b['m']**2,4))
assert len(runs)==23
assert max(r['energy_drift'] for r in runs)<1e-4
assert all(abs(runs[i]['trace'][0]['Q']/runs[j]['trace'][0]['Q']-1)<1e-6 for i,j in ((2,21),(8,22)))
assert runs[19]['min_Xstep']>0 and runs[17]['min_Xstep']<0
t=.16; a=.1;s=1-t;B=pi/6
assert t*(B*sqrt(s)-a*s)-(t*B/sqrt(s)-a*(1+2*t))**2/(4*a)>.0592
Path(__file__).with_name('results.json').write_text(json.dumps(runs,indent=2)+'\n')
