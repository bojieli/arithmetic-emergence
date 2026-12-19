"""Common vs internal-only coupling of pair modes. Python stdlib and C++17."""
from pathlib import Path
import os,json,math,subprocess,tempfile
src=r"""
#include <iostream>
#include <iomanip>
#include <cmath>
#include <vector>
#include <complex>
using namespace std;
using C=complex<double>;
void run(int r,int full,int n,int sub,double sigma,int L=160,double a=.004,double b=0){
    double q=M_PI*r/6,m=sqrt(1+q*q),h=1./n,dt=h/sub;
    int M=2*L*n,steps=64*n*sub;
    vector<C> v(M+1),u(M+1),w(M+1);
    vector<double> N(M+1),Mass(M+1);
    for(int j=0;j<=M;j++){
        double x=j*h-L,V=1+a*x+b*x*x;
        N[j]=full?V:1;
        Mass[j]=full?m*m:1+q*q*V*V;
        if(j&&j<M) u[j]=sqrt(m/sqrt(Mass[j]))*exp(-x*x/(4*sigma*sigma));
    }
    auto F=[&](int j){
        return N[j]*(.5*n*n*((N[j]+N[j+1])*(u[j+1]-u[j])+(N[j]+N[j-1])*(u[j-1]-u[j]))-N[j]*Mass[j]*u[j]);
    };
    for(int j=1;j<M;j++)v[j]=u[j]*(C(1,dt*N[j]*sqrt(Mass[j])))+.5*dt*dt*F(j);
    double Q0=0;
    for(int s=0;s<=steps;s++){
        for(int j=1;j<M;j++) w[j]=2.*u[j]-v[j]+dt*dt*F(j);
        if(s==0||s==steps){
            double xsum=0,Q=0,x2=0,minq=0;
            for(int j=1;j<M;j++){
                double x=j*h-L,z=imag(conj(w[j]-v[j])*u[j])/(2*dt*N[j]);
                xsum+=x*z;Q+=z;x2+=x*x*z;minq+=min(0.,z);
            }
            if(!s)Q0=Q;
            cout<<r<<' '<<full<<' '<<n<<' '<<sub<<' '<<sigma<<' '<<L<<' '<<a<<' '<<b<<' '<<s*dt<<' '<<xsum/Q<<' '<<sqrt(x2/Q-pow(xsum/Q,2))<<' '<<Q/Q0-1<<' '<<minq/Q<<'\n';
        }
        v.swap(u);u.swap(w);
    }
}
int main(){
    cout<<setprecision(16);
    for(int r:{0,1,2,6})for(int f:{0,1}){
        for(int n:{4,8,16,32})run(r,f,n,4,8);
        run(r,f,16,8,8);
        for(double s:{1.,2.,4.,12.})run(r,f,16,4,s);
        run(r,f,16,4,8,200);
        run(r,f,16,4,8,160,0.);
        for(int n:{8,16,32})run(r,f,n,4,8,160,.004,.00001);
    }
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'fall'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    log=subprocess.check_output([exe],text=True).splitlines()
def point(ratio,full,a,b,t,steps=2048):
    dt=t/steps
    def f(x,p):
        V=1+a*x+b*x*x; d=a+2*b*x
        return (V*p/math.hypot(1,p),-d*math.hypot(1,p)) if full else (p,-ratio**2*V*d)
    def step(z,v,h):return tuple(a+h*b for a,b in zip(z,v))
    z=(0.,0.)
    for _ in range(steps):
        i=f(*z);j=f(*step(z,i,dt/2));k=f(*step(z,j,dt/2));l=f(*step(z,k,dt))
        z=step(z,tuple(a+2*b+2*c+d for a,b,c,d in zip(i,j,k,l)),dt/6)
    return z[0]
rows=[]
for i in range(0,len(log),2):
    pair=[]
    for line in log[i:i+2]:
        pair.append(dict(zip('r full n sub sigma L a b t x width drift negative'.split(), map(float,line.split()))))
    u,v=pair
    v.update(x0=u['x'],dx=v['x']-u['x'])
    q=math.pi*v['r']/6
    ratio=q/math.sqrt(1+q*q)
    a,t=v['a'],v['t']
    v['point']=((1/math.cosh(a*t) if v['full'] else math.cos(ratio*a*t))-1)/a if a else 0.
    numeric=point(ratio,v['full'],a,v['b'],t)
    if v['b']:v['point']=numeric
    else:assert abs(v['point']-numeric)<1e-10
    v['error']=v['x']-v['point']
    rows.append(v)
    if v['n']==32 or v['sigma']==1:print(v['r'],v['full'],v['sigma'],v['x0'],v['x'],v['point'],v['error'])
print('drift',max(abs(x['drift']) for x in rows),'negative',min(x['negative'] for x in rows))
def redshift(r,full,k,n,N=.92):
    q=math.pi*r/6
    dt=1/(4*n)
    def freq(B):
        omega=math.sqrt(1+q*q*(1 if full else B*B)+(2*n*math.sin(k/(2*n)))**2)*(B if full else 1)
        # Solve discrete oscillator recurrence for a plane mode. Measure zero
        # crossings without using omega to choose the sampling times.
        c=2-(omega*dt)**2
        prev,cur=1-.5*(omega*dt)**2,1.
        zeros=[]
        for j in range(256*4*n):
            nex=c*cur-prev
            if cur>0>=nex:zeros.append(dt*(j+cur/(cur-nex)))
            prev,cur=cur,nex
        return math.tau*(len(zeros)-1)/(zeros[-1]-zeros[0])
    theory=N if full else math.sqrt((1+q*q*N*N+k*k)/(1+q*q+k*k))
    return dict(r=r,full=full,k=k,n=n,ratio=freq(N)/freq(1.),theory=theory)
rates=[redshift(r,f,k,n) for r in (0,1,2,6) for f in (0,1) for k in (0.,1.,3.) for n in (4,8,16,32)]
for r in rates:
    if r['n']==32 and not r['full']:print(r)
assert max(abs(r['drift']) for r in rows)<1.e-11
assert max(abs(r['x0']) for r in rows)<1.e-11
assert max(abs(r['x']) for r in rows if r['a']==0)<1.e-11
assert len(rows)==112
for i in range(0,len(rows),14):
    y=rows[i:i+14]
    assert abs(y[9]['x']-y[2]['x'])<1.e-10
    for trio in (y[1:4],y[11:]):
        x,z,w=[q['x'] for q in trio]
        if abs(x)>1.e-9:assert 3.9<(x-z)/(z-w)<4.1
assert max(abs(r['ratio']-r['theory']) for r in rates if r['n']==32)<2.e-5
Path(__file__).with_name('results.json').write_text(json.dumps(dict(fall=rows,rates=rates),indent=2)+'\n')
