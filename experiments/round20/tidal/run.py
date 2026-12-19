"""One freely falling logarithmic rotor in a prescribed lapse."""
from pathlib import Path
import subprocess,os,math as m,tempfile,json,concurrent.futures
src=r"""
#include <cmath>
#include <cstdio>
#include <cstdlib>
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
 int r=atoi(argv[1]),L=atoi(argv[2]),m=atoi(argv[3]),sub=atoi(argv[4]),box=atoi(argv[5]),flat=atoi(argv[6]);
 double pi=acos(-1.),a=.1,h=1./m,dt=h/sub,C=1+pow(2*m*m*sin(pi*r/(12*m*m)),2),w=sqrt(C+3*a);
 int mid=box*m,n=2*mid,steps=2*L*m*sub;
 auto lapse=[&](double x){double c=cosh(x/L);return flat?1.:1-.2/(c*c);};
 vector<double>x(n+1),N(n+1),M(n+1);
 vector<Z>u(n+1),v(n+1),s(n+1);
 for(int j=0;j<=n;j++){
    double z=x[j]=.5*L+(j-mid)*h;
    N[j]=lapse(z);M[j]=lapse(z+.5*h);
    u[j]={exp(-.5*a*pow(z-.5*L,2)),0};
    v[j]={u[j].a,-dt*N[j]*w*u[j].a};
 }
 u[0]=u[n]=v[0]=v[n]={0,0};
 auto F=[&](int j,double lm){
   Z lap=M[j]*(u[j+1]-u[j])+M[j-1]*(u[j-1]-u[j]);
   return N[j]*((m*m)*lap-(N[j]*(C+2*a-a*lm))*u[j]);
 };
 for(int j=1;j<n;j++)v[j]=v[j]+(.5*dt*dt)*F(j,log(max(1e-220,sq(u[j]))));
 double q0=0,e0=0,dq=0,de=0,minamp=10,prev=0,phase=0,tau=0,rate0=0,mx=0,neg=0,amax=0;
 for(int t=0;t<=steps;t++){
    double q=0,X=0,E=0,J=0,q2=0,negative=0;
    for(int j=1;j<n;j++){
       double rho=sq(u[j]),lm=log(max(1e-220,rho));
       s[j]=2.*u[j]-v[j]+(dt*dt)*F(j,lm);
       Z vel=(.5/dt)*(s[j]-v[j]);
       double qq=im(u[j],vel)/N[j];q+=qq;X+=x[j]*qq;q2+=x[j]*x[j]*qq;negative+=min(qq,0.);
       J-=M[j]*im(u[j],u[j+1])/h;
       E+=sq(vel)/N[j]+M[j]*sq(u[j+1]-u[j])*m*m+N[j]*(C+3*a-a*lm)*rho;
    }
    E+=M[0]*m*m*sq(u[1]);
    if(!t){q0=q;e0=E;}
    dq=max(dq,abs(q/q0-1));de=max(de,abs(E/e0-1));neg=max(neg,-negative/q);
    X/=q;
    double dX=J/q,rate=sqrt(pow(lapse(X),2)-dX*dX);
    if(t==1)amax=dX/dt;
    if(!isfinite(rate)||!isfinite(X))return 2;
    double id=mid+(X-L*.5)*m;
    int i=floor(id);
    double f=id-i;
    if(i<=0||i+2>=n)return 3;
    Z z=(-f*(f-1)*(f-2)/6)*u[i-1]+((f+1)*(f-1)*(f-2)/2)*u[i]+(-(f+1)*f*(f-2)/2)*u[i+1]+((f+1)*f*(f-1)/6)*u[i+2];
    minamp=min(minamp,sqrt(sq(z)));
    double phi=atan2(z.b,z.a);
    if(t){
        tau+=.5*dt*(rate0+rate);
        double dphi=remainder(phi-prev,2*pi);phase+=dphi;
        mx=max(mx,abs(dphi));
    }
    prev=phi;rate0=rate;
    if(t==steps){
        for(double y:{X,dX,phase/w,tau,dq,de,neg,minamp,mx,sqrt(q2/q-X*X),w,amax})
            printf("%.16g ",y);
    }
    v.swap(u);s.swap(u);
 }
}
"""
def ray():
    # s=t/L, y=x/L, p=momentum/mass, z=proper time/L.
    def f(y,p,z):
        u=m.tanh(y);N=.8+.2*u*u;G=m.sqrt(1+p*p)
        return N*p/G,-.4*u*(1-u*u)*G,N/G
    def step(x,y,h):return [a+b*h for a,b in zip(x,y)]
    z=[.5,0.,0.]
    h=1/4096
    for _ in range(8192):
        a=f(*z);b=f(*step(z,a,h/2));c=f(*step(z,b,h/2));d=f(*step(z,c,h))
        z=step(z,[p+2*q+2*r+s for p,q,r,s in zip(a,b,c,d)],h/6)
    return z
refs=ray()
def run(case):
    r,L,n,sub,box,flat=case
    data=subprocess.check_output([exe,*map(str,case)],text=True)
    v=dict(zip('x vx phase_time tau dq de negative minamp max_step width omega initial_accel'.split(),map(float,data.split())))
    v.update(r=r,L=L,n=n,sub=sub,box=box,flat=flat)
    if not flat:
        v.update(point=L*refs[0],point_time=L*refs[2],position_error=v['x']/L-refs[0],path_error=v['tau']/L-refs[2],clock_error=(v['phase_time']-v['tau'])/L)
    return v
def compute():
    global exe
    cases=[]
    for r in (0,1):
        for L in (6,12,24,48,96):
            for n in (4,8,16):
                cases.append((r,L,n,4,24+L//2,0))
        cases+=[(r,24,8,4,72,0),(r,24,8,8,36,0),(r,24,16,4,36,1)]
    cases.extend((r,96,8,4,144,0) for r in (0,1))
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'fall'
        subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-ffp-contract=off','-x','c++','-','-o',exe],input=src,text=True,check=True)
        with concurrent.futures.ThreadPoolExecutor(3) as pool:rows=list(pool.map(run,cases))
    print(refs)
    for j in range(2):
        for i in range(18*j,18*j+15,3):
            a,b,c=rows[i:i+3]
            keys=('position_error','clock_error','path_error')
            print(j,c['L'],c['x'],c['phase_time'],c['tau'],*(round((4*c[k]-b[k])/3,10) for k in keys))
    for k in ['de','dq','negative','max_step']:print(k,max(x[k] for x in rows))
    print('minamp',min(x['minamp'] for x in rows))
    def g(y):
        u=m.tanh(y)
        return (.8+.2*u*u)*.4*u*(1-u*u)
    coef=[0,.32,0,-.24,0,-.08]
    for _ in range(2):
        der=[i*x for i,x in enumerate(coef)][1:]
        coef=[a-b for a,b in zip(der+[0,0],[0,0]+der)]
    second=sum(x*m.tanh(.5)**i for i,x in enumerate(coef))
    grid=[i/32 for i in range(-800,801)]
    weights=[m.exp(-.1*x*x) for x in grid]
    estimates=[]
    for j in range(2):
        for i in range(18*j,18*j+15,3):
            a,b,c=rows[i:i+3]
            L=c['L']
            d=dict(r=j,L=L)
            for k in ('position_error','clock_error','path_error','initial_accel'):
                d[k]=(4*c[k]-b[k])/3
                d[k+'_sensitivity']=abs(d[k]-(4*b[k]-a[k])/3)
            d['launch_exact']=-sum(w*g(.5+x/L) for w,x in zip(weights,grid))/sum(weights)/L
            d['launch_point']=-g(.5)/L
            d['launch_expansion']=-(g(.5)+2.5*second/L**2)/L
            estimates.append(d)
            print(L,d['initial_accel'],d['launch_exact'],d['launch_point'],d['launch_expansion'],d['clock_error_sensitivity'])
        assert abs(rows[18*j+13]['x']-rows[36+j]['x'])<1e-8
    assert max(x['dq'] for x in rows)<1e-10 and max(x['de'] for x in rows)<3e-6
    assert max(abs(z['initial_accel']/z['launch_exact']-1) for z in estimates)<1e-6
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(ray=refs,runs=rows,extrapolations=estimates),indent=2)+'\n')
if __name__=='__main__':compute()
