"""Curved-path phase test. Python 3 with C++17."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import os,math,subprocess,tempfile,json
src=r"""
#include <iostream>
#include <cmath>
#include <complex>
#include <vector>
#include <iomanip>
using namespace std;
using C=complex<double>;
int main(int argc,char**argv){
 int m=atoi(argv[1]),r=atoi(argv[2]),gauge=atoi(argv[4]),div=atoi(argv[5]),L=atoi(argv[6]);
 double v=atof(argv[3]),h=1./m,dt=h/div,a=.1,B=acos(-1.)*r/6,chi=gauge*B/2,
 beta=(a+hypot(a,B))/2,lambda=pow(2*m*m*sin(B/(2*m*m)),2),
 mass=1+lambda+a,omega=sqrt(mass+2*beta),g=1/sqrt(1-v*v);
 int c=m*L,n=2*c+1,M=n*n;
 vector<C> u(M),old(M),next(M),lx(n),ly(n);
 for(int i=0;i<n;i++){
    lx[i]=polar(1.,-chi*(i-c)*h*h);ly[i]=polar(1.,(B-chi)*(i-c)*h*h);
 }
 for(int i=1;i<n-1;i++)for(int j=1;j<n-1;j++){
    int l=i*n+j;
    double x=(i-c)*h,y=(j-c)*h;
    u[l]=exp(C(-beta*(g*g*x*x+y*y)/2,(chi-B/2)*x*y-g*omega*v*x));
    old[l]=u[l]*C(beta*g*g*v*x,g*omega);
 }
 auto interpolate=[&](double X,double Y,int kind=0){
    double x=X*m+c,y=Y*m+c;
    int i=int(x),j=int(y);
    C z=0;
    for(int p=-1;p<=2;p++)for(int q=-1;q<=2;q++){
        double w=1;
        for(int k=-1;k<=2;k++){
            if(k!=p)w*=(x-i-k)/(p-k);
            if(k!=q)w*=(y-j-k)/(q-k);
        }
        int l=(i+p)*n+j+q;
        C value=u[l];
        if(kind==1)value=(next[l]-old[l])/(2*dt);
        if(kind==2)value=(lx[j+q]*u[l+n]-conj(lx[j+q])*u[l-n])/(2*h);
        if(kind==3)value=(ly[i+p]*u[l+1]-conj(ly[i+p])*u[l-1])/(2*h);
        z+=w*value*polar(1.,chi*(X*Y-(i+p-c)*(j+q-c)*h*h));
    }
    return z;
 };
 cout<<setprecision(16);
 for(int t=0;t<=6*m*div;t++){
    double Q=0,S=0,X=0,Y=0,I=0,J=0;
    bool read=t%(max(1,m*div/48))==0;
    for(int i=1;i<n-1;i++)for(int j=1;j<n-1;j++){
        int l=i*n+j;
        C lap=lx[j]*u[l+n]+conj(lx[j])*u[l-n]+ly[i]*u[l+1]+conj(ly[i])*u[l-1]-4.*u[l];
        double z=norm(u[l]);
        C acc=lap*double(m*m)-(mass-a*log(max(z,1e-120)))*u[l];
        if(t==0)old[l]=u[l]-dt*old[l]+.5*dt*dt*acc;
        next[l]=2.*u[l]-old[l]+dt*dt*acc;
        if(read){
            double q=imag(conj(u[l])*(next[l]-old[l]))/(2*dt);
            Q+=q;S+=z;X+=q*(i-c);Y+=q*(j-c);I+=z*(i-c);J+=z*(j-c);
        }
    }
    if(read){
        X*=h/Q;Y*=h/Q;I*=h/S;J*=h/S;
        C z=interpolate(X,Y),w=interpolate(I,J);
        cout<<t*dt<<" "<<omega<<" "<<Q<<" "<<X<<" "<<Y<<" "<<arg(z)<<" "<<abs(z)<<" "<<I<<" "<<J<<" "<<arg(w)<<" "<<abs(w);
        for(int k=1;k<=3;k++)cout<<" "<<imag(interpolate(X,Y,k)/z);
        for(int k=1;k<=3;k++)cout<<" "<<imag(interpolate(I,J,k)/w);
        cout<<"\n";
    }
    old.swap(u);u.swap(next);
 }
}
"""
cases=[(m,r,v,0,6,16) for m in (2,4,8) for r in (0,1) for v in (0,.4)]
cases.extend([(8,1,.4,1,6,16),(8,1,.4,0,12,16),(8,-1,.4,0,6,16),
              (8,1,.4,0,6,12),(8,1,0,0,6,12),(16,1,.4,0,6,12),(16,1,0,0,6,12),(8,1,0,0,12,16)])
def launch(case):
    lines=subprocess.check_output([exe,*map(str,case)],text=True).splitlines()
    return [list(map(float,line.split())) for line in lines]
def integrate(case,records,n,step=1):
    m,r,v,gauge,div,L=case
    B=math.pi*r/6
    raw=connection=tau=adjust=intrinsic=slip=0
    speed=[]
    data=records[::step]
    omega=data[0][1]
    for a,b in zip(data,data[1:]):
        dt=b[0]-a[0]
        x,y,p,A=a[n:n+4]
        X,Y,P,C=b[n:n+4]
        speed.append(math.hypot(X-x,Y-y)/dt)
        d=dt*math.sqrt(1-speed[-1]**2)
        tau+=d
        off=11 if n==3 else 14
        E,kx,ky=[.5*(i+j) for i,j in zip(a[off:off+3],b[off:off+3])]
        assert E>0
        mu=math.sqrt(E*E-kx*kx-ky*ky)
        intrinsic+=(mu-omega)*d
        slip+=E*dt+kx*(X-x)+ky*(Y-y)-mu*d
        adjust+=d*math.sqrt(omega**2-.2*math.log(math.sqrt(A*C)))
        raw+=math.remainder(P-p,math.tau)
        connection+=B*((x+X)*(Y-y)/2-gauge*(X*Y-x*y)/2)
    return dict(X=X,Y=Y,amplitude=C,peak_speed=max(speed),raw=raw,connection=connection,phase=raw+connection,
                tau=tau,omega=omega,ideal=omega*tau,residual=raw+connection-omega*tau,
                amplitude_adjusted=raw+connection-adjust,intrinsic=intrinsic,slip=slip,
                closure=raw+connection-omega*tau-intrinsic-slip)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'run'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-x','c++','-','-o',exe],input=src,text=True,check=True)
    with ThreadPoolExecutor(3) as pool: traces=dict(zip(cases,pool.map(launch,cases)))
out=[]
for case,rows in traces.items():
    m,r,v,gauge,div,L=case
    rest=traces[m,abs(r),0,0,div,L]
    rec=dict(case=case,charge=max(abs(row[2]/rows[0][2]-1) for row in rows))
    for n,name in ((3,'charge_path'),(7,'intensity_path')):
        calc=integrate(case,rows,n)
        baseline=integrate(case,rest,n)['phase']/6
        calc['rest_rate']=baseline
        calc['calibrated_residual']=calc['phase']-baseline*calc['tau']
        calc['fractional_error']=calc['calibrated_residual']/(baseline*calc['tau'])
        calc['half_sampling_change']=integrate(case,rows,n,2)['residual']-calc['residual']
        rec[name]=calc
    out.append(rec)
    print(case,*(round(rec['charge_path'][key],8) for key in ('tau','raw','connection','residual','calibrated_residual','fractional_error','half_sampling_change','amplitude_adjusted')),
          'intensity',round(rec['intensity_path']['calibrated_residual'],8))
assert max(i['charge'] for i in out)<1e-10
for k in ['charge_path','intensity_path']:
    assert abs(out[11][k]['phase']-out[12][k]['phase'])<1e-9
    assert abs(out[11][k]['phase']-out[14][k]['phase'])<1e-9
    assert abs(out[11][k]['phase']-out[15][k]['phase'])<1e-8
    for i in [3,7,11,17]:
        print(k,i,*(out[i][k][w] for w in ['residual','intrinsic','slip','closure','peak_speed']))
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
