"""Exact transverse ansatz. Run with Python 3.9+ and a C++17 compiler."""
import json,math,subprocess,tempfile,concurrent.futures
from pathlib import Path
src=r"""
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <vector>
#include <algorithm>
using namespace std;
struct Z{double a,b;};
Z operator+(Z a,Z b){return {a.a+b.a,a.b+b.b};}
Z operator-(Z a,Z b){return {a.a-b.a,a.b-b.b};}
Z operator*(double s,Z b){return {s*b.a,s*b.b};}
double sq(Z a){return a.a*a.a+a.b*a.b;}
double im(Z a,Z b){return a.a*b.b-a.b*b.a;}
int main(int argc,char**argv){
 double ell=atof(argv[1]),box=atof(argv[4]),courant=atof(argv[5]);
 int m=atoi(argv[2]),mode=atoi(argv[3]);
 bool flat=mode!=0,rest=mode==2;
 const double v=rest?0:.4,g=1/sqrt(1-v*v),omega=2,h=ell/m,dt=courant*h,pi=acos(-1.);
 int mid=lround(box/h),n=2*mid;
 auto lapse=[&](double x){double c=cosh(x/6);return flat?1.:1-.25/(c*c);};
 vector<double>x(n+1),N(n+1),M(n+1);
 vector<Z> u(n+1),old(n+1),next(n+1);
 for(int j=0;j<=n;j++){
    double y=x[j]=(j-mid)*h;
    N[j]=lapse(y);M[j]=lapse(y+h/2);
    double d=g*(y+12)/ell,r=exp(-d*d/2),p=-omega*v*d;
    u[j]={r*cos(p),r*sin(p)};
    Z vel=(N[j]*g/ell)*Z{v*d*u[j].a-omega*u[j].b,v*d*u[j].b+omega*u[j].a};
    old[j]=u[j]-dt*vel;
 }
 old[0]=old[n]=u[0]=u[n]={0,0};
 auto kick=[&](int j,double mass){
    Z lap=M[j]*(u[j+1]-u[j])+M[j-1]*(u[j-1]-u[j]);
    return (courant*courant*N[j])*(lap-(N[j]*(3-log(mass))/(m*m))*u[j]);
 };
 for(int j=1;j<n;j++) old[j]=old[j]+.5*kick(j,max(1e-270,sq(u[j])));
 double Q0=0,E0=0,maxQ=0,maxE=0,prevx=0,prevrate=0,prevphase=0,unwrapped=0,proper=0,maxstep=0,minamp=10,maxamp=0,maxv=0,neg=0;
 for(int t=0;t*dt<=70;t++){
    double Q=0,X=0,E=0,F=0,qn=0;
    for(int j=1;j<n;j++){
        double r=sq(u[j]);
        double logM=log(max(1e-270,r));
        Z grad=u[j+1]-u[j];
        Z lap=M[j]*grad+M[j-1]*(u[j-1]-u[j]);
        next[j]=2.*u[j]-old[j]+(courant*courant*N[j])*(lap-(N[j]*(3-logM)/(m*m))*u[j]);
        Z vel=(.5/dt)*(next[j]-old[j]);
        double q=im(u[j],vel)/N[j];
        Q+=q;X+=x[j]*q;qn+=min(q,0.);
        F-=M[j]*im(u[j],u[j+1])/h;
        E+=sq(vel)/N[j]+M[j]*sq(grad)/(h*h)+N[j]*(4-logM)*r/(ell*ell);
    }
    E+=M[0]*sq(u[1])/(h*h);
    X/=Q;
    double L=lapse(X),speed=(F/Q)/L;
    assert(isfinite(speed)&&abs(speed)<1.);
    maxv=max(maxv,abs(speed));neg=max(neg,-qn/Q);
    double rate=L*sqrt(1-speed*speed);
    E*=.5*pi*ell*ell*h;Q*=pi*ell*ell*h;
    double i=X/h+mid;int j=floor(i);double f=i-j;
    assert(j>0&&j+2<n);
    Z z=(-f*(f-1)*(f-2)/6)*u[j-1]+((f+1)*(f-1)*(f-2)/2)*u[j]+(-(f+1)*f*(f-2)/2)*u[j+1]+((f+1)*f*(f-1)/6)*u[j+2];
    double phase=atan2(z.b,z.a);
    minamp=min(minamp,sqrt(sq(z)));maxamp=max(maxamp,sqrt(sq(z)));
    if(t==0){Q0=Q;E0=E;assert(abs(X+12)<1e-10);}
    else{
        maxQ=max(maxQ,abs(Q/Q0-1));maxE=max(maxE,abs(E/E0-1));
        double da=remainder(phase-prevphase,2*pi);
        maxstep=max(maxstep,abs(da));
        bool stop=rest?t*dt>=60.:X>=12;
        double w=!stop?1:rest?(60-(t-1)*dt)/dt:(12-prevx)/(X-prevx);
        unwrapped+=w*da;
        proper+=dt*w*(prevrate+.5*w*(rate-prevrate));
        if(stop){
            for(double s:{(t-1+w)*dt,ell*unwrapped/omega,unwrapped/(2*pi),proper,Q0,maxQ,E0,maxE,minamp,maxamp,maxstep,maxv,neg})
                printf("%.16g ",s);
            return 0;
        }
    }
    prevphase=phase;prevx=X;prevrate=rate;
    old.swap(u);u.swap(next);
 }
 return 2;
}
"""
keys="transit phase_time cycles charge_path_time Q_initial max_Q_drift E_initial max_E_drift min_amplitude max_amplitude max_phase_step peak_local_speed negative_charge_fraction".split()
def solve(args):
    ell,m,mode,box,courant=args
    vals=list(map(float,subprocess.check_output([str(exe),*map(str,args)],text=True).split()))
    assert len(vals)==len(keys)
    row=dict(ell=ell,m=m,mode=['well','flat','rest'][mode],box=box,courant=courant,**dict(zip(keys,vals)))
    assert abs(row['Q_initial']/(2*math.pi**1.5*ell**2)-1)<1e-10 and row['max_Q_drift']<1e-10
    assert row['max_phase_step']<1 and row['min_amplitude']>.3
    print(args,*(round(row[k],8) for k in ('transit','phase_time','charge_path_time','min_amplitude','max_E_drift')),flush=True)
    return row
if __name__=='__main__':
    cases=[(ell,m,0,28,.5) for ell in (1,.5,.25,.125) for m in (8,16,32,64)]
    cases+=[(.5,m,mode,28,.5) for mode in (1,2) for m in (16,32,64)]
    cases+=[(ell,32,0,44,.5) for ell in (1,.5,.25,.125)]
    cases+=[(ell,32,0,28,.25) for ell in (1,.5,.25,.125)]
    cases+=[(ell,128,0,28,.5) for ell in (1,.5,.25)]
    with tempfile.TemporaryDirectory() as folder:
        exe=Path(folder)/'wave'
        subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off','-x','c++','-','-o',str(exe)],input=src,text=True,check=True)
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            rows=list(pool.map(solve,cases))
    def lapse(x):return 1-.25/math.cosh(x/6)**2
    def point(M):
        h=24/M;e=lapse(-12)/math.sqrt(.84)
        L=[lapse(-12+(j+.5)*h) for j in range(M)]
        t=[h/(r*math.sqrt(1-(r/e)**2)) for r in L]
        return math.fsum(t),math.fsum(x*r*r/e for x,r in zip(t,L))
    T,tau=point(262144)
    assert abs(T-50.439168884)<1e-8 and abs(tau-37.35433492)<1e-8
    summary=[]
    fields=['transit','phase_time','charge_path_time']
    for mode,ell in [('well',u) for u in (1,.5,.25,.125)]+[('flat',.5),('rest',.5)]:
        group=[r for r in rows if r['ell']==ell and r['mode']==mode]
        main={r['m']:r for r in group if r['courant']==.5 and r['box']==28}
        P,Q=(T,tau) if mode=='well' else (60,60*(math.sqrt(.84) if mode=='flat' else 1))
        R=dict(mode=mode,ell=ell,finest=max(main),target_arrival=P,target_phase=Q)
        for k in fields:
            def rich(m):return (4*main[m][k]-main[m//2][k])/3
            j=max(main)
            R[k]=rich(j)
            R[k+'_spread']=abs(rich(j)-rich(j//2))
            R[k+'_box']=next((r[k]-main[32][k] for r in group if r['box']==44),None)
            R[k+'_step']=next((r[k]-main[32][k] for r in group if r['courant']==.25),None)
        R.update(cycles=R['phase_time']/(math.pi*ell),point_cycles=Q/(math.pi*ell),phase_minus_path=R['phase_time']-R['charge_path_time'])
        summary.append(R)
        print('extrapolated',R)
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(point_T=T,point_tau=tau,summary=summary,runs=rows),indent=2)+'\n')
