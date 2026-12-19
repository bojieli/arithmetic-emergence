"""Finite-binding pair with an independently weighted relative central Laplacian."""
from pathlib import Path
from math import pi,sin,cos,sqrt
import subprocess, tempfile, json, os, cmath, random
src=r"""
#include <cmath>
#include <iostream>
#include <vector>
#include <iomanip>
using namespace std;
vector<double> basevec;
double solve(int L,double U,int sector,double a,double b,double c){
    double pi=acos(-1.),B=2*pi*sector/12*(8/U)*(8/U);
    int n=2*L+1,M=n*n*n,mid=M/2;
    double k[3]={a,b,c};
    struct edge{int i,j,d;double t,s,delta;};
    vector<edge> edges;
    vector<double> outside(M),f(M),z(M);
    f[mid]=1;
    for(int x=-L;x<=L;x++)for(int y=-L;y<=L;y++)for(int w=-L;w<=L;w++){
        int i=mid+x*n*n+y*n+w;
        int r[3]={x,y,w},inc[3]={n*n,n,1};
        double q[3]={k[0]-B*y,k[1]+B*x,k[2]};
        for(int d=0;d<3;d++){
            double t=2*cos(q[d]/2);
            if(r[d]<L)edges.push_back({i,i+inc[d],d,t,sin(q[d]/2),4*pow(sin(q[d]/4),2)});
            if(abs(r[d])==L)outside[i]+=t*t;
        }
    }
    int iter=0;
    for(;iter<400;iter++){
        fill(z.begin(),z.end(),0.);

        for(auto &e:edges){z[e.i]+=e.t*f[e.j];z[e.j]+=e.t*f[e.i];}
        // Fix the central amplitude at one. Solve for the binding shift
        // directly, avoiding subtraction of nearby energies of order U.
        double shift=z[mid],m=U+shift;
        z[mid]=m;
        double res=0;
        for(int i=0;i<M;i++)res+=(z[i]-m*f[i])*(z[i]-m*f[i]);
        if(res<1e-26){
            double ext=0,v[3]={},norm=0;
            for(int i=0;i<M;i++){ext+=outside[i]*f[i]*f[i];norm+=f[i]*f[i];}
            for(auto &e:edges)v[e.d]+=2*e.s*f[e.i]*f[e.j]/norm;
            if(sector==0 && a==0 && b==0 && c==0)basevec=f;
            double overlap=0,delta=0;
            for(int i=0;i<M;i++)overlap+=basevec[i]*f[i];
            for(auto &e:edges)delta+=e.delta*(basevec[e.i]*f[e.j]+basevec[e.j]*f[e.i]);
            cout<<delta/overlap<<" "<<L<<" "<<U<<" "<<sector<<" "<<a<<" "<<b<<" "<<c<<" "<<shift<<" "<<v[0]<<" "<<v[1]<<" "<<v[2]<<" "<<1/norm<<" "<<sqrt(res/norm)<<" "<<sqrt(ext/norm)<<" "<<iter<<"\n";
            return shift;
        }
        for(int i=0;i<M;i++)f[i]=z[i]/m;
    }
    throw 1;
}
int main(){
    cout<<setprecision(17);
    for(double U:{32.,64.,128.,256.,512.,1024.}){
        double h=8/U;
        int L=U<64?11:(U<128?9:7);
        for(int sector=0;sector<=6;sector++){
            double q=acos(-1.)*sector/6;
            double target_mass=sqrt(1+q*q);
            solve(L,U,sector,0,0,0);
            for(double beta:{.6,.8}){
                double k=h*target_mass*beta/sqrt(1-beta*beta);
                solve(L,U,sector,k,0,0);
                solve(L,U,sector,0,k,0);
                solve(L,U,sector,0,0,k);
                solve(L,U,sector,k/3,k*2/3,k*2/3);
            }
        }
    }
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'pair'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True).splitlines()
fields='delta L U sector kx ky kw shift vx vy vw onsite inner_residual outer_residual iterations'.split()
rows=[dict(zip(fields,map(float,x.split()))) for x in raw]
assert len(rows)==378
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def norm(a):
    return sqrt(dot(a,a))
for i,row in enumerate(rows):
    basevec=rows[i//63*63]
    rest=rows[i//9*9]
    U=row['U'];h=8/U;r=row['sector']
    A=U/(2*h*h)
    alpha=pi*r/6
    B=alpha*h*h
    rotor=4*sin(B/2)**2/h**4
    mlim=sqrt(1+alpha**2)
    m=sqrt(1+A*rest['delta']+rotor)
    w=sqrt(1+A*row['delta']+rotor)
    assert abs(A*(row['delta']-(basevec['shift']-row['shift'])))<5e-9
    k=[row['k'+d]/h for d in 'xyw']
    v=[row['v'+d]*A*h/(2*w) for d in 'xyw']
    pred=[j/sqrt(mlim**2+dot(k,k)) for j in k]
    R=(w-dot(k,v))/m
    truebeta=norm(v)
    residual=norm((row['inner_residual'],row['outer_residual']))
    gap=U+row['shift']-12
    if not norm(k):
        row.update(offset2_mass2=1+A*(24/U-basevec['shift']+row['delta'])+rotor,
                   offset4_mass2=1+A*(24/U+288/U**3-basevec['shift']+row['delta'])+rotor,
                   binding_only_mass2=1+A*row['delta'],rotor_only_mass2=1+rotor,
                   weak_rotor_mass2=1+A*row['delta']+h*h*rotor,
                   strong_rotor_mass2=1+A*row['delta']+rotor/(h*h),
                   binding_coefficient=A*row['delta']/h**4)
    row.update(h=h,p=round(12/h**2),m=m,m_prediction=mlim,omega=w,wavenumber=k,velocity=v,beta=round(norm(pred),2),
        velocity_error=norm([x-y for x,y in zip(v,pred)]),measured_speed=truebeta,
        rate=R,rate_at_predicted_speed=sqrt(1-dot(pred,pred)),rate_at_measured_speed=sqrt(1-truebeta**2),
        phase_error=R-sqrt(1-truebeta**2),spatial_component_error_estimate=4*residual/gap*A*h/(2*w),
        relative_rest_error=m/mlim-1)
for U in [32,64,128,256,512,1024]:
    subs=[x for x in rows if x['U']==U]
    print('h',8/U,'max_mass_rel',max(abs(r['relative_rest_error']) for r in subs),'solver',max(r['spatial_component_error_estimate'] for r in subs))
    for beta in [.6,.8]:
        u=[x for x in subs if x['beta']==beta]
        print(beta,min(x['rate'] for x in u),max(x['rate'] for x in u),max(x['velocity_error'] for x in u),max(abs(x['phase_error']) for x in u))
    print('masses',[round(x['m'],10) for x in subs if not x['beta']])
    print('offset and scaling', subs[0]['offset2_mass2'], subs[0]['offset4_mass2'],subs[-9]['binding_coefficient'],subs[-9]['binding_only_mass2'])
    assert subs[0]['offset2_mass2']<0 and subs[0]['offset4_mass2']>.9
    assert len(subs)==63
    for j in range(0,63,9):
        for s in (1,5):
            x,y=subs[j+s],subs[j+s+1]
            assert abs(x['omega']-y['omega'])<1e-8
            assert abs(x['velocity'][0]-y['velocity'][1])<1e-8
assert max(r['spatial_component_error_estimate'] for r in rows)<3e-11
assert max(abs(e['phase_error']) for e in rows[-63:])<4.1e-5
assert max(abs(e['relative_rest_error']) for e in rows[-63:])<6e-10
assert abs(rows[-9]['binding_coefficient']-pi**2/2)<0.0005
for j in range(100):
    p=12*(4**(j%6));r=(13*j)%p;t=(823*j)%p
    f=lambda d:cmath.exp(2j*pi*((r*d)%p)/p)
    assert abs(2*f(t)-f(t-1)-f(t+1)-4*sin(pi*r/p)**2*f(t))<1e-12
print(rows[-9]['weak_rotor_mass2'],rows[-9]['strong_rotor_mass2'])
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
