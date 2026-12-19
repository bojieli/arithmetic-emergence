from pathlib import Path
import json,math as m,cmath
def roots(D,C,w,a):
    # (D-x²)(D-x²-2a)-4(wx+C)²
    c=[D*(D-2*a)-4*C*C,-8*w*C,2*a-2*D-4*w*w,0,1]
    def f(x):return sum(t*x**i for i,t in enumerate(c))
    z=[cmath.rect(3*w+m.sqrt(abs(D)),m.tau*(j+.21)/4) for j in range(4)]
    for i in range(200):
        zn=[x-f(x)/m.prod(x-y for y in z if x!=y) for x in z]
        err=max(abs(x-y) for x,y in zip(z,zn));z=zn
        if err<1e-12:break
    assert max(abs(f(x))/(1+abs(x)**4) for x in z)<1e-9
    return z
def params(p,a,r,q,level=0):
    ds=12/p;R=m.tau*r/p;Q=m.tau*q/p
    w=m.sqrt(1+3*a+(2*m.sin(R/2)/ds)**2)
    D=4*m.cos(R)*(m.sin(Q/2)/ds)**2+2*a*level
    C=m.sin(R)*m.sin(Q)/ds**2
    return D,C,w
def trial(p,a,r,q):
    D,C,w=params(p,a,r,q)
    z=max(roots(D,C,w,a),key=lambda x:x.imag)
    return dict(p=p,a=a,r=r,q=q,frequency=z.real,growth=max(0,z.imag))
out=[]
for p in (48,192,768,3072):
 for a in (.025,.05,.1,.2,1):
    for r in (0,1,2,3,6):
        row=trial(p,a,r,1)
        out.append(row)
        if p==3072:print(a,r,round(row['growth'],6))
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
import subprocess,tempfile
src=r"""
#include <iostream>
#include <vector>
#include <complex>
#include <cmath>
#include <iomanip>
using namespace std;
using C=complex<double>;
int main(){
 int p,r;double a,w,nu,rate,br,bi,e,sub;
 while(cin>>p>>r>>a>>w>>nu>>rate>>br>>bi>>e>>sub){
 double ds=12./p,dt=ds/sub,b=1+3*a;
 int T=round(100/dt);dt=100./T;
 vector<C> u(p),old(p),next(p),ref(p),refold(p),refnext(p),wave(p);
 double E0=0,Emax=0,A0=0;C I(0,1);
 auto rhs=[&](vector<C>&v,int j){return (v[(j+1)%p]+v[(j+p-1)%p]-2.*v[j])/(ds*ds)-(b-a*log(norm(v[j])))*v[j];};
 vector<C> vel(p);
 for(int j=0;j<p;j++){
   C y=exp(I*(2*M_PI*j/p)),z=exp(I*(2*M_PI*r*j/p)),B(br,bi),s(rate,-nu);
   wave[j]=conj(y);ref[j]=z;
   u[j]=z*(1.+e*C(real(y),real(B*y)));
   vel[j]=I*w*u[j]+e*z*C(real(s*y),real(s*B*y));
 }
 for(int j=0;j<p;j++){
   old[j]=u[j]-dt*vel[j]+(.5*dt*dt)*rhs(u,j);
   refold[j]=ref[j]-dt*I*w*ref[j]+(.5*dt*dt)*rhs(ref,j);
 }
 for(int t=0;t<=T;t++){
    if(t==0||t==T||t==T/2){
       C sa=0,sb=0;double energy=0;
       for(int j=0;j<p;j++){
         C z=u[j]/ref[j]-1.;
         sa+=real(z)*wave[j];sb+=imag(z)*wave[j];
         energy+=norm((u[j]-old[j])/dt+.5*dt*rhs(u,j))+norm((u[(j+1)%p]-u[j])/ds)+(b+a-a*log(norm(u[j])))*norm(u[j]);
       }
       double A=sqrt(norm(sa)+norm(sb));
       if(!t){E0=energy;A0=A;}
       cout<<setprecision(14)<<t*dt<<" "<<A/A0<<" "<<abs(energy/E0-1.)<<" ";
    }
    for(int j=0;j<p;j++){
       next[j]=2.*u[j]-old[j]+dt*dt*rhs(u,j);
       refnext[j]=2.*ref[j]-refold[j]+dt*dt*rhs(ref,j);
    }
    old.swap(u);u.swap(next);refold.swap(ref);ref.swap(refnext);
 }
 cout<<endl;
 }}
"""
cases=[]
for p,sub in [(48,12),(96,12),(96,24),(192,24)]:
 for a,r in [(.1,0),(.1,1),(.1,2),(.1,3),(.025,3),(.2,0)]:
    D,C,w=params(p,a,r,1)
    z=max(roots(D,C,w,a),key=lambda z:(round(z.imag,9),z.real if z.real<=0 else -10*z.real))
    b=2j*(w*z+C)/(D-z*z)
    cases.append((p,r,a,w,z.real,z.imag,b.real,b.imag,1e-6,sub))
with tempfile.TemporaryDirectory() as d:
    subprocess.run(['c++','-O3','-std=c++17','-x','c++','-','-o',d+'/check'],input=src,text=True,check=True)
    lines=subprocess.check_output([d+'/check'],input=''.join(' '.join(map(str,row))+'\n' for row in cases),text=True).splitlines()
tests=[]
for row,line in zip(cases,lines):
    t,a0,d0,t1,a1,d1,t2,a2,d2=map(float,line.split())
    est=m.log(a2)/t2
    tests.append(dict(p=row[0],r=row[1],a=row[2],sub=row[-1],theory=row[5],observed_rate=est,gain50=a1,gain100=a2,drift=max(d1,d2)))
    if row[0]==192:print(tests[-1])
assert len(tests)==24
Path('results.json').write_text(json.dumps(dict(linear=out,nonlinear=tests),indent=2)+'\n')
