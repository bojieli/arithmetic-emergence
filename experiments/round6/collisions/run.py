"""Generate results with Python 3 and a temporary C++17 solver."""
import json, math, os, subprocess, tempfile
from pathlib import Path

source=r'''
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <vector>
using namespace std;
const double pi=acos(-1.), v=.6, g=1.25;
void trial(int pair,double speed,int n) {
    double h=1./n,dt=h/2, boost=1/sqrt(1-speed*speed);
    int T=16, M=56*n, K=2*n*T;
    vector<double> q(2*M+1),p(q),z(q);
    auto exact=[&](double x,double t) {
        double X=boost*(x-speed*t), U=boost*(t-speed*x);
        if(!pair) return 4*atan(exp(X));
        return 4*atan(sinh(g*v*U)/(v*cosh(g*X)));
    };
    for(int i=0;i<=2*M;i++) {
        q[i]=exact((i-M)*h,-T);
        p[i]=exact((i-M)*h,-T-dt);
    }
    // From now on only the two initial frames drive the interior evolution.
    double E0=0,P0=0,driftE=0,driftP=0;
    for(int k=-K;k<=K;k++) {
        double t=k*dt;
        z[0]=0; z[2*M]=pair?0:2*pi;
        for(int i=1;i<2*M;i++)
            z[i]=2*q[i]-p[i]+.25*(q[i+1]+q[i-1]-2*q[i])-dt*dt*sin(q[i]);
        if(k%(2*n)==0) {
            double E=0,P=0,err=0,maxabs=0,peak=0;
            vector<double> roots;
            for(int i=1;i<2*M;i++) {
                double ux=(q[i+1]-q[i-1])/(2*h),ut=(z[i]-p[i])/(2*dt);
                double density=.5*(ut*ut+ux*ux)+1-cos(q[i]);
                E+=density*h; P-=ut*ux*h;
                peak=max(peak,density);
                maxabs=max(maxabs,abs(q[i]));
                err=max(err,abs(q[i]-exact((i-M)*h,t)));
                double a=abs(q[i])-pi,b=abs(q[i+1])-pi;
                if((a<=0&&b>0)||(a>0&&b<=0))
                    roots.push_back((i-M-a/(b-a))*h);
            }
            if(k==-K){ E0=E; P0=P; }
            driftE=max(driftE,abs(E-E0));
            driftP=max(driftP,abs(P-P0));
            printf("%d %.12g %d %.12g %.17g %.17g %.17g %.17g %.17g %.17g %.17g",
                   pair,speed,n,t,E,P,err,driftE,driftP,peak,maxabs);
            for(double r: roots)printf(" %.17g",r);
            puts("");
        }
        p.swap(q); q.swap(z);
    }
}
int main(){
    for(double speed:{-.8,-.4,0.,.4,.8,.95})trial(0,speed,40);
    for(int n:{5,10,20,40,80})for(double boost:{0.,.3})trial(1,boost,n);
}
'''

def simulate():
    with tempfile.TemporaryDirectory() as temp:
        exe=Path(temp)/'wave'
        subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',str(exe)],input=source,text=True,check=True)
        raw=subprocess.check_output([exe],text=True)
    runs={}
    for row in raw.splitlines():
        kind,speed,n,t,E,P,error,dE,dP,peak,magnitude,*centers=map(float,row.split())
        runs.setdefault((int(kind),speed,int(n)),[]).append(dict(t=t,E=E,P=P,
            max_field_error=error,max_energy_drift=dE,max_momentum_drift=dP,
            density_peak=peak,max_abs_field=magnitude,centers=centers))
    return runs

def main():
    runs=simulate()
    out={'single':[],'scattering':[]}
    for (kind,speed,n),r in runs.items():
        assert len(r)==33
        first,last=r[0],r[-1]
        mass=20 if kind else 8
        E=mass/math.sqrt(1-speed**2)
        P=E*speed
        def velocities(i):
            return [(x-y)/4 for x,y in zip(r[i+4]['centers'],r[i]['centers'])]
        s=dict(speed=speed,h=1/n,exact_E=E,exact_P=P,
               measured_E=last['E'],measured_P=last['P'],
               mass_shell=math.sqrt(last['E']**2-last['P']**2),
               max_E_drift_relative=last['max_energy_drift']/E,
               max_P_drift_over_E=last['max_momentum_drift']/E,
               final_field_error=last['max_field_error'],
               incoming=velocities(0),outgoing=velocities(28))
        if not kind:
            assert abs(s['outgoing'][0]-speed)<.002
            out['single'].append(s)
        else:
            s['outgoing_exact']=[(speed+w)/(1+speed*w) for w in (-.6,.6)]
            s['trace']=r
            if speed==0:
                s['through_shift']=last['centers'][1]-first['centers'][0]-.6*32
                s['asymptotic_shift']=-2*math.log(.6)/1.25
            if n==80:
                assert s['final_field_error']<.01 and s['max_E_drift_relative']<.001
                assert max(abs(x-y) for x,y in zip(s['outgoing'],s['outgoing_exact']))<.001
            out['scattering'].append(s)
        print({k:round(v,8) if isinstance(v,float) else v for k,v in s.items() if k!='trace'})
    for speed in (0,.3):
        a=[s for s in out['scattering'] if s['speed']==speed]
        for x,y in zip(a,a[1:]):
            y['observed_final_order']=math.log2(x['final_field_error']/y['final_field_error'])
        assert 1.9<a[-1]['observed_final_order']<2.1
    Path('results.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    main()
