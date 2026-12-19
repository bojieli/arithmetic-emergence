"""Contact preparation and unbound transport in the neutral finite-binding model."""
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
        for(double k:{0.,h,.8*acos(-1.),acos(-1.)})solve(L,U,0,k,k,k);
    }
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'pair'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True).splitlines()
fields='delta L U sector kx ky kw shift vx vy vw onsite inner_residual outer_residual iterations'.split()
rows=[dict(zip(fields,map(float,x.split()))) for x in raw]
assert len(rows)==24
# Gaussian in all three center momenta times a relative sine wave,
# propagated by the exact positive-frequency root. Uniform relative torus.
def packet(h,s0,width,center=0.8*pi,relative=pi/32,N=512,T=1):
    from math import exp,atan2
    # 4*pi-periodic center momentum on a half-step grid, relative
    # lattice plane waves. Physical center coordinates are j*h/2.
    dk=4*pi/N
    a=round(center/dk)
    rad=round(6*width/dk)
    I=range(a-rad,a+rad+1)
    U=8/h;A=U/(2*h*h)
    f={j:exp(-((j*dk-center)/width)**2/4) for j in I}
    eps={j:-4*cos(j*dk/2)*cos(relative) for j in I}
    def omega(i,j,l):
        return sqrt(1+A*(s0+U+eps[i]+eps[j]+eps[l]))
    corr=0j;norm=0
    for j in I:
        for l in I:
            g=f[j]**2*f[l]**2
            for i in I:
                norm+=g*f[i]**2
                if i+1 in f:
                    corr+=g*f[i]*f[i+1]*cmath.exp(1j*T*(omega(i+1,j,l)-omega(i,j,l)))
    speed=sqrt(3)*h*cmath.phase(corr)/(dk*T)
    assert abs(corr)/norm>.9
    return dict(h=h,N=N,width=width,q=relative,center=center,T=T,group_measured=speed,concentration=abs(corr)/norm)

packs=[]
for i,row in enumerate(rows):
    h=8/row['U'];u=row['U'];A=u/(2*h*h)
    s0=rows[i//4*4]['shift']
    K=row['kx']
    w2=1+A*row['delta']
    P=row['onsite']
    continuum_norm=1-P
    continuum_energy=1-P*w2/(1+A*s0)
    Q=pi/32
    broad_w=sqrt(1+A*(u+s0-12*cos(K/2)*cos(Q)))
    v=sqrt(3)*h*A*sin(K/2)*cos(Q)/broad_w
    vb=sqrt(3)*h*A*row['vx']/(2*sqrt(w2))
    row.update(h=h,continuum_norm=continuum_norm,displacement_energy_above=continuum_energy,omega_bound=sqrt(w2),v_bound=vb,omega_broad=broad_w,v_broad=v)
    if i%4==2:
        for width in (.08,.04):
            ex=packet(h,s0,width,N=1024)
            ex['error']=ex['group_measured']-v
            assert abs(ex['error'])<.002
            packs.append(ex)
        print(h,'v',v,ex['group_measured'],'bound v',vb,'continuum P',continuum_norm,'continuum E',continuum_energy,'rest E',rows[i-2]['displacement_energy_above'])
        assert ex['group_measured']>1.1
    if i%4==3:
        assert abs(continuum_norm)<1e-13 and abs(continuum_energy)<1e-12
        assert row['v_broad']>1
print('amplitude',max(abs(x['error']) for x in packs))
print('fixed k',[(r['h'],r['v_broad'],r['v_bound']) for r in rows[1::4]])
assert abs(rows[-2]['displacement_energy_above']-cos(.4*pi)**2)<1e-6
assert abs(rows[-3]['v_bound']-sqrt(3)/2)<1e-5
assert max(abs(x['error']) for x in packs[1::2])<.00027
assert all(abs(a['error'])>3.8*abs(b['error']) for a,b in zip(packs[::2],packs[1::2]))
Path(__file__).with_name('results.json').write_text(json.dumps(dict(rows=rows,packets=packs),indent=2)+'\n')
