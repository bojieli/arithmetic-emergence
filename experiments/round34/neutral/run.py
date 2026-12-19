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
    const double h=1./m,dt=h/div,pi=acos(-1.),B=pi*r/6,a=.1,b=.5*(a+hypot(a,B)),
        M=1+pow(2*m*m*sin(pi*r/(12*m*m)),2)+a,om=sqrt(M+2*b),g=1/sqrt(1-v*v),q=g*om*v;
    int c=m*L,n=2*c+1,N=n*n,steps=T*m*div;
    vector<C> u(N),old(N),z(N),link(n);
    for(int i=0;i<n;i++)link[i]=polar(1.,B*h*h*(i-c));
    for(int i=1;i<n-1;i++)for(int j=1;j<n-1;j++){
        double x=(i-c)*h,y=(j-c)*h;
        int k=i*n+j;
        u[k]=exp(C(-b*(g*g*x*x+y*y)/2,-q*x-B*x*y/2));
        old[k]=C(b*g*g*x*v,g*om)*u[k];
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
            cout<<m<<" "<<coupling<<" "<<v<<" "<<T<<" "<<L<<" "<<div<<" "<<r<<" "<<om<<" "<<t*dt<<" "<<X<<" "<<Y<<" "<<Xi<<" "<<Yi<<" "<<sqrt(R/S-Xi*Xi-Yi*Yi)<<" "<<over/S<<" "<<abs(amp)/S<<" "<<mx<<" "<<Q<<" "<<H<<" "<<araw<<" "<<abs(plain)/S<<" "<<phase<<"\n";
        }
        old.swap(u);u.swap(z);
    }
}
int main(){
    cout<<setprecision(16);
    for(int m:{2,4,8}){
        for(double a:{0.,.1,1.,4.})solve(m,a,.4);
        solve(m,4.,0);
    }
    solve(8,4.,.4,12,16,12);
    solve(4,4.,.4,12,20);
    solve(4,4.,-.4);
    solve(4,4.,.4,12,16,6,0);
    for(double a:{0.,4.,16.})solve(4,a,.4,36,28);
    for(double a:{4.,16.})solve(4,a,.1,36,28);
    solve(4,4.,.4,36,36);
    solve(4,4.,.4,36,28,12);
    solve(8,16.,.1,36,16);
    solve(4,16.,.1,96,28);
    solve(4,0.,.1,36,28);
    solve(4,16.,0.,96,28);
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'pair'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True).splitlines()
fields='m coupling v T L div r omega t X Y Xi Yi radius overlap coherence peak Q H rawphase rawamp phase'.split()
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
    print(*(round(b[k],5) for k in ('m','coupling','v','T','L','div','r','X','Y','radius','overlap')),*(round(r[k],6) for k in ('late','phase_rate','nominal_sr','min_coherence','energy_drift','max_peak')))
for r in runs[-10:]:
    print('long',r['maxX'],r['maxTime'],r['min_overlap'],r['path_clock'],r['unadjusted_rate'],r['min_unadjusted'])
print('check',runs[13]['path_clock'],max(r['charge_drift'] for r in runs))
assert len(runs)==30
assert max(x['max_peak'] for x in runs)<1.05 and max(x['charge_drift'] for x in runs)<1e-12
assert max(x['energy_drift'] for x in runs)<1e-4
slow=runs[-3]
assert all(x['X']<y['X'] for x,y in zip(slow['trace'],slow['trace'][1:]))
slow['rest_calibrated']=slow['phase_rate']/runs[-1]['phase_rate']
print(slow['rest_calibrated'],slow['max_sep'],slow['trace'][0]['radius'],slow['min_coherence'],slow['path_clock'])
Path(__file__).with_name('results.json').write_text(json.dumps(runs,indent=2)+'\n')
