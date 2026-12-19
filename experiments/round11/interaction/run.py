"""Axis Green function on the infinite cubic lattice. Python 3 stdlib."""
import math as m
from pathlib import Path
import json

def quadrature(n):
    """Legendre polynomial roots and weights mapped to [0, 1]."""
    samples=[]
    for i in range(n):
        z=m.cos(m.pi*(i+.75)/(n+.5))
        for _ in range(15):
            p,q=1.,0.
            for k in range(1,n+1):
                p,q=((2*k-1)*z*p-(k-1)*q)/k,p
            dp=n*(q-z*p)/(1-z*z)
            z-=p/dp
            if abs(p/dp)<1e-15: break
        assert abs(p/dp)<1e-15
        samples.append(((1+z)/2,1/((1-z*z)*dp*dp)))
    assert abs(sum(w for z,w in samples)-1)<1e-14
    return samples

def kernel(s,n):
    grid=quadrature(n)
    # Integrate kx exactly and map triangular half of the remaining quadrant.
    terms=[]
    for u,wu in grid:
        ky=m.pi*u
        for v,wv in grid:
            kz=ky*v
            h=s+4*(m.sin(ky/2)**2+m.sin(kz/2)**2)
            q=2*m.asinh(m.sqrt(h)/2)
            terms.append((q,u*wu*wv/m.sinh(q)))
    return [m.fsum(w*m.exp(-q*r) for q,w in terms) for r in range(132)]

out={}
import os,subprocess,tempfile
def infinite(n):
    g0,g2=kernel(0,n),kernel(2,n)
    def inter(r):
        long=2*(g0[r-1]+g0[r+1]-2*g0[r])
        return [-2*g2[r],long,-long/2]
    rows=[]
    for r in (2,4,8,16,32,64,128):
        E=inter(r); F=[a-b for a,b in zip(E,inter(r+1))]
        rows.append(dict(r=r,energy=E,force=F,scaled_long=m.pi*r**3*E[1],scaled_force=m.pi*(r+.5)**4*F[1]/3))
    return rows
a,b=infinite(64),infinite(96)
diff=max(abs(u/v-1) for x,y in zip(a,b) for field in ('force','energy') for u,v in zip(x[field],y[field]))
print(diff,b[-1])
assert diff<1.e-6 and abs(b[-1]['scaled_force']-1)<.003
out.update(channels=['density','parallel','transverse'],infinite=b,max_relative_change=diff)
# Coordinate relaxation directly minimizes the original nonlinear energy in a
# periodic box. Each site solves a strictly convex 2-real-variable subproblem.
src=r"""
#include <complex>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <algorithm>
using namespace std;
using C=complex<double>;
constexpr int L=12, V=L*L*L;
int nb[V][6];
C relax(int channel,int R,double e,double &energy,int &count){
  C psi[V],weights[V][6];
  double pot[V]={};
  for(int i=0;i<V;i++){
     psi[i]=1.;
     for(int j=0;j<6;++j) weights[i][j]=1.;
  }
  for(int i:{0,R}){
    if(i<0) continue;
    if(!channel) pot[i]=e;
    else{
      int d=channel-1;
      weights[i][d]=polar(1.,-e);
      weights[nb[i][d]][d+3]=polar(1.,e);
    }
  }
  double change=0;
  for(count=1;count<=3000;count++){
    change=0;
    for(int i=0;i<V;i++){
      C a=0.;
      for(int d=0;d<6;d++) a+=weights[i][d]*psi[nb[i][d]];
      double w=abs(a),t=1.;
      for(int k=0;k<5;k++) t-=(t*(5.-pot[i]+t*t)-w)/(5.-pot[i]+3*t*t);
      C v=a*(t/w);
      change=max(change,abs(v-psi[i]));
      psi[i]=v;
    }
    if(change<3e-14)break;
  }
  long double H=0;
  for(int i=0;i<V;i++){
    double rho=norm(psi[i])-1;
    H+=rho*(.5*rho-pot[i]);
    for(int d=0;d<3;d++)H+=norm(psi[i]-weights[i][d]*psi[nb[i][d]]);
  }
  energy=H;
  return C(change,0.);
}
int main(){
 for(int i=0;i<V;i++) for(int k=1,d=0;d<3;d++,k*=L){
   int x=(i/k)%L;
   nb[i][d]=i+k*(x==L-1?1-L:1);
   nb[i][3+d]=i+k*(x==0?L-1:-1);
 }
 cout<<setprecision(17);
 for(int c=0;c<3;c++) for(double e:{.04,.02,.01,.005}) for(int R:{-1,2,3,4}){
   double H;int steps;
   auto res=relax(c,R,e,H,steps);
   cout<<c<<' '<<e<<' '<<R<<' '<<H<<' '<<res.real()<<' '<<steps<<'\n';
 }
}
"""
with tempfile.TemporaryDirectory() as d:
    binary=Path(d)/'solve'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',binary],input=src,text=True,check=True)
    data=subprocess.check_output([binary],text=True).splitlines()
def periodic(c,r,L=12):
    vals=[4*m.sin(m.pi*i/L)**2 for i in range(L)]
    def term(i,j,k):
        D=vals[i]+vals[j]+vals[k]
        if c==0:return 1/(D+2)
        return vals[i if c==1 else j]/D if D else 0
    return -2*m.fsum(m.cos(m.tau*i*r/L)*term(i,j,k) for i in range(L) for j in range(L) for k in range(L))/L**3
rows=[]
for line in data:
    c,e,r,H,res,n=map(float,line.split()); c,r=int(c),int(r)
    assert res<3.e-14
    if r<0:
        single=H
    else:
        U=(H-2*single)/e**2
        pred=periodic(c,r)
        rows.append(dict(channel=c,epsilon=e,r=r,energy=U,prediction=pred,relative_error=abs(U/pred-1),sweeps=int(n)))
out['finite']=rows
for c in range(3):
    for e in (.04,.02,.01,.005):
        print(c,e,max(x['relative_error'] for x in rows if x['channel']==c and x['epsilon']==e))
assert len(rows)==36
for i,limit in enumerate((0.0007,0.00001,0.00001)):
    errors=[max(x["relative_error"] for x in rows if x["channel"]==i and x["epsilon"]==e) for e in (.04,.02,.01,.005)]
    assert errors[-1]<limit and all(a>b for a,b in zip(errors,errors[1:]))
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
