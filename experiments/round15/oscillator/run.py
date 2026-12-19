"""Dimensionless unit O(4) hedgehog, variational and boosted-slice diagnostics."""
import math as m, json, tempfile, subprocess, os
from pathlib import Path
pi=m.pi
def solve(R,n,mu,k=1):
    N=R*n;h=1/n
    f=[pi*(1-i*h/m.sqrt(i*i*h*h+2.5*k/(1+mu))) for i in range(N+1)]
    f[-1]=0.
    def evaluate(f,full=True):
        e2=[];e4=[]
        if full:g=[0.]*(N+1);d=[0.]*(N+1);a=[0.]*N
        for i in range(N):
            r=(i+.5)*h;u=(f[i+1]-f[i])*n;t=(f[i+1]+f[i])*.5
            x=m.sin(t)**2;y=u*u;r2=r*r
            e2.append(.5*r2*y+x+2*mu*mu*r2*m.sin(.5*t)**2);e4.append(k*x*(y+.5*x/r2))
            if full:
                s=m.sin(2*t);b=.5*r2+k*x
                p=.5*h*(s*(1+k*(y+x/r2))+mu*mu*r2*m.sin(t))
                g[i]+=p-2*b*u; g[i+1]+=p+2*b*u
                z=.25*h*(2*m.cos(2*t)*(1+k*(y+x/r2))+k*s*s/r2+mu*mu*r2*m.cos(t))
                d[i]+=z-2*k*s*u+2*b*n
                d[i+1]+=z+2*k*s*u+2*b*n
                a[i]=z-2*b*n
        E=m.fsum(e2)*h;F=m.fsum(e4)*h
        if full:return E,F,g,d,a
        return E+F
    for it in range(30):
        E,F,g,d,a=evaluate(f)
        pivots=[]
        for i in range(1,N):
            if i>1:
                q=a[i-1]/d[i-1];d[i]-=q*a[i-1];g[i]-=q*g[i-1]
            if d[i]<=0:raise ValueError((R,n,i,it,d[i]))
            pivots.append(d[i])
        step=[0.]*(N+1)
        for i in range(N-1,0,-1):step[i]=(-g[i]-a[i]*step[i+1])/d[i]
        scale=1
        if max(map(abs,step))<1e-12:break
        while scale>1e-6:
            cand=[x+scale*y for x,y in zip(f,step)]
            if evaluate(cand,False)<=E+F+1e-14:break
            scale*=.5
        assert scale>1e-6
        f=cand
    else:raise ValueError('no convergence')
    E,F,g,d,a=evaluate(f)
    M=[h*((i*h)**2+2*m.sin(t)**2) for i,t in enumerate(f)]
    def shifted(l,vector=None):
        u=[0.]*(N+1);z=[0.]*(N+1)
        for i in range(1,N):
            q=a[i-1]/u[i-1] if i>1 else 0
            u[i]=d[i]-l*M[i]-q*a[i-1]
            if u[i]<=0:return False
            if vector is not None:z[i]=M[i]*vector[i]-q*z[i-1]
        if vector is None:return True
        for i in range(N-1,0,-1):z[i]=(z[i]-a[i]*z[i+1])/u[i]
        return z
    lo,hi=0,mu*mu+10
    assert shifted(lo) and not shifted(hi)
    for _ in range(54):
        mid=.5*(lo+hi)
        if shifted(mid):lo=mid
        else:hi=mid
    w=m.sqrt(lo)
    v=[1.]*(N+1)
    for _ in range(3):
        z=shifted(lo-1e-7,v)
        mx=max(z); v=[x/mx for x in z]
    q=[x*y*y for x,y in zip(M,v)]
    residual=max(abs((d[i]-lo*M[i])*v[i]+a[i-1]*v[i-1]+a[i]*v[i+1]) for i in range(1,N))
    r=dict(R=R,n=n,mu=mu,mass=4*pi*(E+F),w=w,frequency_gap=mu-w,fraction_inside_2=sum(q[:2*n+1])/sum(q),fraction_inside_4=sum(q[:4*n+1])/sum(q),rms_radius=m.sqrt(sum((i*h)**2*x for i,x in enumerate(q))/sum(q)),mode_residual=residual,max_gradient=max(map(abs,g[1:-1])),iterations=it)
    print(mu,R,n,w,r['fraction_inside_2'],r['rms_radius'],r['mass'])
    return r,f,v
if __name__=='__main__':
    results=[]
    for mu in (0,1,1.5,2,3,4):
        for R,n in [(8,40),(16,40),(32,40),(16,80),(16,160)]:
            r,f,v=solve(R,n,mu);results.append(r)
    src=r"""
#include <cmath>
#include <vector>
#include <iostream>
#include <iomanip>
using namespace std;
using V=vector<double>;
int main(){
 int N,n,m,T;double A,mu;cin>>N>>n>>m>>T>>mu>>A;
 V f(N+1),v(f),y(f),z(f),s(f),q(f),a(f),profile(f),mode(f),M(f),r2(f);
 double h=1./n,dt=1./m,total=0;
 for(int i=0;i<=N;i++){
   cin>>profile[i]>>mode[i];
   f[i]=profile[i]+A*mode[i];
   r2[i]=(i*h)*(i*h);
   M[i]=(r2[i]+2*pow(sin(profile[i]),2))*h*mode[i];
   total+=M[i]*mode[i];
 }
 double ext=0;
 auto deriv=[&](const V& f,const V& v,bool energy){
   double E=0,far=0,prev=0;
   for(int i=0;i<N;i++){
     double t=(f[i+1]+f[i])*.5, u=(f[i+1]-f[i])*n;
     double st=sin(t),ct=cos(t),sin2=2*st*ct,x=st*st,r=(i+.5)*h,R=r*r,b=.5*R+x;
     double p=.5*h*(sin2*(1+u*u+x/R)+mu*mu*R*st);
     double g=prev+p-2*b*u;
     prev=p+2*b*u;
     double si=sin(f[i]),ci=cos(f[i]),w=r2[i]+2*si*si;
     if(i>0)a[i]=-(g*n+2*si*ci*v[i]*v[i])/w;
     if(energy){
       double e=h*(b*u*u+x+.5*x*x/R+mu*mu*R*2*pow(sin(.5*t),2)+.5*w*v[i]*v[i]);
       E+=e;if(r>8)far+=e;
     }
   }
   if(energy)ext=far*4*M_PI;return E*4*M_PI;
 };
 double E0=deriv(profile,v,true),ext0=ext;
 cout<<setprecision(16);
 for(int j=0;j<=m*T;j++){
    double coord=0;
    for(int i=1;i<N;i++)coord+=M[i]*(f[i]-profile[i]);
    double e=j%(m/4)==0?deriv(f,v,true)-E0:0;
    cout<<j*dt<<" "<<f[n*3/4]<<" "<<coord/total<<" "<<e<<" "<<ext-ext0<<"\n";
    if(j==m*T)break;
    y=f;z=v;s=f;q=v;
    for(int k=0;k<4;k++){
      deriv(y,z,false);
      double B=(k==0||k==3)?dt/6:dt/3,C=k==2?dt:dt/2;
      for(int i=1;i<N;i++){
         s[i]+=B*z[i];q[i]+=B*a[i];
         if(k<3){y[i]=f[i]+C*z[i];z[i]=v[i]+C*a[i];}
      }
    }
    f.swap(s);v.swap(q);
 }
}
"""
    def crosses(t,y):
        roots=[a+(b-a)*u/(u-v) for a,b,u,v in zip(t,t[1:],y,y[1:]) if u>0 and v<=0]
        return dict(roots=roots,omega=m.tau*(len(roots)-1)/(roots[-1]-roots[0]))
    def test(R,n,sub,A):
        T=32;mu=2
        base,f,v=solve(R,n,mu)
        raw=subprocess.check_output([exe],input=f'{R*n} {n} {sub} {T} {mu} {A}\n'+''.join(f'{x} {y}\n' for x,y in zip(f,v)),text=True)
        t,trace,coord,e,ext=zip(*[map(float,line.split()) for line in raw.splitlines()])
        e=e[::sub//4];drift=max(abs(x/e[0]-1) for x in e)
        mode=crosses(t,coord)
        cycles=[coord[m.ceil(x*sub):m.floor(y*sub)+1] for x,y in zip(mode['roots'],mode['roots'][1:])]
        heights=[(max(c)-min(c))/2 for c in cycles]
        peak_ratio=heights[-1]/heights[0];frac=ext[-1]/e[0]
        print('peak',peak_ratio,'far',frac)
        scale=3.5*sub
        ratio=m.sqrt(sum(x*x for x in coord[-int(scale):])/sum(x*x for x in coord[:int(scale)]))
        def radial(tau):
            a=abs(tau)*sub;j=int(a)
            return trace[j]+(trace[j+1]-trace[j])*(a-j)
        def observer(speed):
            # Mean across a Lorentz-contracted shell at one laboratory time.
            gamma=1/m.sqrt(1-speed**2)
            times=[i/(sub*2) for i in range(int(31*gamma*sub*2))]
            u=[speed*.75*((j+.5)/32-1) for j in range(64)]
            signal=[sum(radial(t/gamma-x) for x in u)/len(u)-f[3*n//4] for t in times]
            return crosses(times,signal)
        obs=[observer(speed) for speed in (0,.6,.8)]
        rates=[x['omega']/obs[0]['omega'] for x in obs]
        print('dynamics',R,n,sub,A,mode['omega'],drift,ratio,rates,flush=True)
        return dict(equilibrium=base,steps_per_unit=sub,amplitude=A,run_time=T,initial_excess=e[0],excess_energy_drift=drift,projected_mode=mode,rms_ratio=ratio,cycle_heights=heights,peak_ratio=peak_ratio,exterior_energy_fraction=frac,shell=obs,rates=rates,history_per_quarter=coord[::sub//4])
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'osc'
        subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-x','c++','-','-o',exe],input=src,text=True,check=True)
        runs=[test(*cfg) for cfg in [(32,40,80,.01),(32,40,160,.01),(40,40,80,.01),(32,80,160,.01),(32,40,80,.1),(32,40,80,.3)]]
    assert max(r['mode_residual'] for r in results)<1e-8
    assert max(r['max_gradient'] for r in results)<1e-8
    assert max(r['excess_energy_drift'] for r in runs)<1e-6
    assert abs(runs[3]['projected_mode']['omega']-runs[3]['equilibrium']['w'])<1e-6
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(spectrum=results,dynamics=runs),indent=1)+'\n')
