"""Unforced nonlinear rotor with generic modulated launches and pure-mode control."""
import math as m
import math,subprocess,tempfile,json,cmath
from pathlib import Path
src=r"""
#include <iostream>
#include <iomanip>
#include <cmath>
#include <complex>
#include <vector>
using namespace std;
using Z=complex<double>;
int main(){
 int n,r,d;double eps;
 while(cin>>n>>r>>d>>eps){
 double h=12./n,dt=1./(d*n/12),a=.1,b=1.3,pi=acos(-1.),W=sqrt(b+pow(2*sin(pi*r/n)/h,2));
 const int stride=d*n/12;
 vector<Z> u(n),p(n),basis(n);Z I(0,1);
 for(int j=0;j<n;j++){
 double x=2*pi*j/n;basis[j]=exp(I*double(r)*x);
 u[j]=basis[j]*(1+eps*cos(x))/sqrt(1+.5*eps*eps);
 p[j]=I*W*u[j];
 }
 auto kick=[&](double t){
 for(int j=0;j<n;j++){
 double g=norm(u[j]);Z acc=(u[(j+1)%n]+u[(j+n-1)%n]-2.*u[j])/(h*h);
 if(g>0)acc+=(a*log(g)-b)*u[j];
 p[j]+=t*acc;
 }};
 auto drift=[&](double t){for(int j=0;j<n;j++)u[j]+=t*p[j];};
 double A=1./(2.-cbrt(2.)),B=1.-2.*A;
 double E0=0,Q0=0,P0=0;
 for(int step=0;step<=420*stride;step++){
 if(step%stride==0){
 double E=0,Q=0,P=0,S=0,M=0,minrho=1e20,maxrho=0;Z U=0;
 for(int j=0;j<n;j++){
 Z f=u[(j+1)%n],l=u[(j+n-1)%n];
 double g=norm(u[j]);E+=norm(p[j])+norm((f-u[j])/h)+(g>0?(b+a-a*log(g))*g:0);
 Q+=imag(conj(u[j])*p[j]);P+=real(conj(p[j])*(f-l))/(2*h);
 M+=g;S+=g*g;U+=conj(basis[j])*u[j];minrho=min(minrho,g);maxrho=max(maxrho,g);
 }
 if(!step){E0=E;Q0=Q;P0=P;}
 cout<<setprecision(16)<<step/stride<<" "<<1.-norm(U)/(n*M)<<" "<<n*S/(M*M)<<" "<<minrho<<" "<<maxrho<<" "<<M/n<<" "<<abs(E/E0-1)<<" "<<abs(Q/Q0-1)<<" "<<abs(P/P0-1)<<" "<<Q/n<<" "<<P/n<<"\n";
 }
 if(step==420*stride)break;
 kick(.5*A*dt);drift(A*dt);kick(.5*(A+B)*dt);drift(B*dt);kick(.5*(B+A)*dt);drift(A*dt);kick(.5*A*dt);
 }
 }
}
"""
cases=[(n,r,d,.001) for n,d in [(48,6),(96,6),(96,12),(192,6),(384,6)] for r in [1,2]]
cases.extend((96,r,6,e) for e in [0,.01,.0001] for r in (1,2))
def theory(n,r):
    h=12/n
    R=m.tau*r/n;Q=m.tau/n
    D=4*m.cos(R)*(m.sin(Q/2)/h)**2
    C=m.sin(R)*m.sin(Q)/h**2
    w=m.sqrt(1.3+(2*m.sin(R/2)/h)**2)
    def poly(z):return (D-z*z)*(D-z*z-.2)-4*(w*z+C)**2
    roots=[4*cmath.exp(1j*m.tau*(j+.12)/4) for j in range(4)]
    for _ in range(100):
        tmp=[x-poly(x)/m.prod(x-y for y in roots if x!=y) for x in roots]
        err=max(abs(x-y) for x,y in zip(tmp,roots))
        roots=tmp
        if err<1e-13:break
    assert max(abs(poly(x)) for x in roots)<1e-10
    return max(z.imag for z in roots)
def calc(case,rows):
    n,r,d,e=case
    w=math.sqrt(1.3+(2*math.sin(math.pi*r/n)*n/12)**2)
    assert abs(rows[0][9]-w)<1e-12
    assert all(math.isfinite(x) for row in rows for x in row)
    assert len(rows)==421
    peak=max(rows,key=lambda x:x[1])
    cross=next((x[0] for x in rows if x[1]>.05),None)
    fit=[(x[0],.5*math.log(x[1])) for x in rows if 95<=x[0]<=145] if r==2 and e==.001 else None
    slope=sum((t-120)*v for t,v in fit)/sum((t-120)**2 for t,v in fit) if fit else None
    res=dict(n=n,r=r,d=d,eps=e,peak=peak[1],peak_t=peak[0],cross=cross,initial_Q=rows[0][9],initial_P=rows[0][10],
           peak_ipr=max(x[2] for x in rows),minrho=min(x[3] for x in rows),maxrho=max(x[4] for x in rows),
           energy=max(x[6] for x in rows),charge=max(x[7] for x in rows),momentum=max(x[8] for x in rows),
           slope=slope,samples=[x[:6] for x in rows[::10]])
    res['growth_theory']=theory(n,r)
    if slope:assert abs(slope-res['growth_theory'])<.001
    assert res['charge']<1e-11 and res['energy']<1e-6
    assert (res['peak']>.4)==(r==2 and e>0)
    return res
with tempfile.TemporaryDirectory() as t:
    subprocess.run(['c++','-std=c++17','-O3','-x','c++','-','-o',t+'/test'],input=src,text=True,check=True)
    rows=subprocess.check_output([t+'/test'],input=''.join('%d %d %d %s\n'%case for case in cases),text=True).splitlines()
assert len(rows)==len(cases)*421
out=[]
for j,c in enumerate(cases):
    r=calc(c,[list(map(float,line.split())) for line in rows[j*421:(j+1)*421]])
    out.append(r)
    print(c,*[r[key] for key in ('peak','peak_t','cross','peak_ipr','energy','charge','momentum','slope')])
assert abs(out[3]['peak']-out[5]['peak'])<2e-6
assert abs(out[7]['peak']-out[9]['peak'])<.003
assert out[13]['cross']<out[3]['cross']<out[15]['cross']
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
