"""Requires Python 3.10+ and a C++17 compiler; no external packages."""
from pathlib import Path
import math, json, subprocess, tempfile, csv, io, cmath, random
root=Path(__file__).resolve().parent
src=r"""
#include <vector>
#include <complex>
#include <iostream>
#include <iomanip>
#include <cmath>
#include <algorithm>
using namespace std;
using C=complex<double>;
constexpr double tau=6.2831853071795864769;
int main(){
    cout<<setprecision(13)<<"n,p,k,v,sub,L,t,Q,E,M,X,Y,Xq,Ye,Ypred,sigma,peak,Py\n";
    int n,p,k,sub,L;double v;
    while(cin>>n>>p>>k>>v>>sub>>L){
        int N=L*n, side=2*N+3, J=side, I=side*side, size=I*side;
        double h=1./n,dt=h/sub,g=1/sqrt(1-v*v),B=tau*k*n*n/p;
        vector<C> a(size),b(size),c(size),phase(side);
        for(int i=-N;i<=N;i++){
          phase[i+N+1]=polar(1.,tau*k*i/p);
          double x=i*h;
          for(int j=-N;j<=N;j++)for(int l=-N;l<=N;l++){
            int u=(i+N+1)*I+(j+N+1)*J+l+N+1;
            a[u]=polar(exp(-.5*(g*g*x*x+(j*j+l*l)*h*h)),-2*g*v*x);
            b[u]=a[u]*C(g*g*v*x,2*g);
          }
        }
        double predicted=0,prev=0;
        for(int it=0;it<=6*n*sub;it++){
          double Q=0,E=0,M=0,X=0,Y=0,Xq=0,Ye=0,r2=0,peak=0,Py=0;
          bool emit=it%(n*sub)==0;
          for(int i=-N;i<=N;i++){
            C U=phase[i+N+1];double x=i*h;
            for(int j=-N;j<=N;j++)for(int l=-N;l<=N;l++){
                int u=(i+N+1)*I+(j+N+1)*J+l+N+1;
                C f=a[u],yp=U*a[u+J],ym=conj(U)*a[u-J];
                double r=norm(f),W=1-log(max(r,1e-300));
                C F=(a[u-I]+a[u+I]+yp+ym+a[u+1]+a[u-1]-6.*f)*double(n*n)-W*f;
                C dot;
                if(it==0){dot=b[u];b[u]=f-dt*dot+.5*dt*dt*F;}
                c[u]=2.*f-b[u]+dt*dt*F;
                if(it)dot=(c[u]-b[u])/(2*dt);
                double q=imag(conj(f)*dot);
                Xq+=x*q;
                if(!emit)continue;
                double y=j*h;
                double e=norm(dot)+(1+W)*r;
                auto link=[&](C w,bool bound){return (bound?1.:.5)*norm(w-f)*n*n;};
                e+=link(a[u-I],i==-N)+link(a[u+I],i==N)+link(ym,j==-N)+link(yp,j==N)+link(a[u-1],l==-N)+link(a[u+1],l==N);
                Q+=q;E+=e;M+=r;X+=x*r;Y+=y*r;Ye+=y*e;r2+=(x*x+y*y+l*l*h*h)*r;peak=max(peak,r);
                Py+=real(conj(dot)*(a[u+J]-a[u-J]))*.5*n;
            }
          }
          if(it)predicted-=B*(prev+Xq)*dt;
          prev=Xq;
          if(emit){
            double dv=h*h*h;
            cout<<n<<','<<p<<','<<k<<','<<v<<','<<sub<<','<<L<<','<<it*dt<<','<<Q*dv<<','<<E*dv<<','<<M*dv<<','<<X/M<<','<<Y/M<<','<<Xq/Q<<','<<Ye/E<<','<<predicted/E<<','<<sqrt(r2/M-(X*X+Y*Y)/(M*M))<<','<<peak<<','<<Py*dv<<'\n';
          }
          swap(a,b);swap(a,c);
        }
    }
}
"""
def run():
    cases=[(n,16*n*n,k,.4,5,8) for n in [2,3,4] for k in [0,1,-1]]
    cases.extend([(4,256,1,.4,10,8),(3,144,1,.4,5,10),(3,144,1,0,5,8),(3,144,1,-.4,5,8),(3,288,1,.4,5,8),(3,144,2,.4,5,8),(3,144,1,.4,10,8)])
    with tempfile.TemporaryDirectory() as d:
        cpp=Path(d)/'mag.cpp';cpp.write_text(src);exe=Path(d)/'mag'
        subprocess.run(['c++','-O3','-std=c++17',str(cpp),'-o',str(exe)],check=True)
        data=subprocess.run([str(exe)],text=True,capture_output=True,check=True,input=''.join(' '.join(map(str,c))+'\n' for c in cases))
    rows=[{k:float(v) for k,v in r.items()} for r in csv.DictReader(io.StringIO(data.stdout))]
    assert len(rows)==len(cases)*7
    return [rows[7*i:7*i+7] for i in range(len(cases))]

def sectors():
    rng=random.Random(836)
    err=0.;plaq=0.;checks=0
    def W(f):return (1-math.log(abs(f)**2))*f if f else 0.
    for p in (3,5,8):
        for k in range(p):
            q=lambda z: cmath.exp(1j*math.tau*((k*z)%p)/p)
            for x in range(-5,6):
                f,xp,xm,yp,ym,wp,wm=[complex(rng.uniform(-1,1),rng.uniform(-1,1)) for _ in range(7)]
                h=1/3
                projected=(xp+xm+q(x)*yp+q(-x)*ym+wp+wm-6*f)/h**2-W(f)
                for z in range(p):
                    F=q(z)*f
                    graph=(q(z)*xp+q(z)*xm+q(z+x)*yp+q(z-x)*ym+q(z)*wp+q(z)*wm-6*F)/h**2-W(F)
                    err=max(err,abs(graph-q(z)*projected));checks+=1
                for a in range(-3,4):
                    for b in range(-3,4):
                        plaq=max(plaq,abs(q((x+a)*b)*q(-x*b)-q(a*b)))
    # A two-character mixture at a single site generates sidebands.
    p=11
    v=[W(1+.4*cmath.exp(1j*math.tau*z/p)) for z in range(p)]
    spec=[abs(sum(u*cmath.exp(-1j*math.tau*k*z/p) for z,u in enumerate(v))/p) for k in range(p)]
    assert err<1e-10 and plaq<1e-12 and spec[2]>.01
    return dict(checks=checks,max_error=err,phase_error=plaq,mixed_sidebands=spec)
def stationary():
    B=math.pi/8;a=(1+math.sqrt(1+B*B))/2
    def f(x,y,w):return cmath.exp(-.5*(a*(x*x+y*y)+w*w)-.5j*B*x*y)
    residual=[]
    for n in [2,4,8,16,32,64]:
        h=1/n;errors=[]
        for i in range(-4,5):
            for j in range(-4,5):
                for l in range(-4,5):
                    x,y,w=i/2,j/2,l/2
                    z=f(x,y,w);u=cmath.exp(1j*B*x*h)
                    lap=(f(x+h,y,w)+f(x-h,y,w)+u*f(x,y+h,w)+u.conjugate()*f(x,y-h,w)+f(x,y,w+h)+f(x,y,w-h)-6*z)/h**2
                    errors.append(abs(-(2*a+2)*z-lap+(1-math.log(abs(z)**2))*z))
        residual.append(max(errors))
    assert all(3.6<u/v<4.1 for u,v in zip(residual,residual[1:]))
    return dict(width_parameter=a,frequency=math.sqrt(2*a+2),residual=residual)
def verify(g):
    assert len(g)==16
    assert all(abs(a[-1]['Y'])<1e-12 for a in [g[0],g[3],g[6],g[11]])
    for i in [0,3,6]:
        assert abs(g[i+1][-1]['Y']+g[i+2][-1]['Y'])<1e-11
        assert g[i+1][-1]['Y']<-.9
    assert abs(g[7][-1]['Y']-g[9][-1]['Y'])<.003
    assert abs(g[4][-1]['Y']-g[10][-1]['Y'])<1e-9
    assert abs(g[4][-1]['Y']+g[12][-1]['Y'])<1e-10
    residuals=[abs(g[i][-1]['Ye']-g[i][-1]['Ypred']) for i in [1,4,7]]
    assert residuals[0]>residuals[1]>residuals[2]
    def drift(tag):return max(abs(r[tag]/a[0][tag]-1) for a in g for r in a)
    assert drift('Q')<1e-9 and drift('E')<.005
    return dict(max_energy_drift=drift('E'),max_charge_drift=drift('Q'),moment_residuals=residuals)
if __name__=='__main__':
    tests=sectors();tests['stationary']=stationary()
    g=run()
    tests.update(verify(g));print(tests)
    (root/'results.json').write_text(json.dumps({'tests':tests,'runs':g},indent=2)+'\n')
