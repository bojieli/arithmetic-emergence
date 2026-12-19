"""Does a real tagged packet carry a proper-time clock? Python 3 and C++17."""
import math,os,json,tempfile,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
src=r"""
#include <iostream>
#include <iomanip>
#include <vector>
#include <cmath>
#include <complex>
#include <array>
using namespace std;
using C=complex<double>;
double force(double x){return x==0?0:x*(.1*log(x*x)-1.3);}
double osc(double t){
    int n=ceil(abs(t)*256)+1;
    double h=t/n,a=1,b=0;
    for(int i=0;i<n;i++){
        double k=force(a),l=force(a+h*b/2),m=force(a+h*(b+h*k/2)/2),p=force(a+h*(b+h*l/2));
        a+=h*(b+h*(k+l+m)/6);
        b+=h*(k+2*l+2*m+p)/6;
    }return a;
}
int main(int argc,char**argv){
 int m=atoi(argv[1]),n=121,div=atoi(argv[3]),T=120*div,L=m*m*n;
 double v=atof(argv[2]),eps=atof(argv[4]),dt=1./div,B=2*acos(-1.)/5,a=.1,g=1/sqrt(1-v*v),b=hypot(a,B/2),F=sqrt(1+2*b+a)*atof(argv[5]);
 vector<double> u(5*L),p(5*L),f(5*L),u0(n),u1(n),core(L);
 vector<array<int,6>> links(5*L);
 auto ix=[&](int i,int j,int w,int r){return (((w+n)%n*m+(i+m)%m)*m+(j+m)%m)*5+(r+2*m)%5;};
 C root[5];for(int r=0;r<5;r++)root[r]=polar(1.,-B*r);
 for(int k=0;k<n;k++){
    double w=remainder(k,n);
    u0[k]=osc(-g*v*w);u1[k]=osc(g*(-dt-v*w));
    for(int i=0;i<m;i++)for(int j=0;j<m;j++){
        double x=remainder(i,m),y=remainder(j,m),R=x*x+y*y;
        for(int r=0;r<5;r++){
            int l=ix(i,j,k,r);
            links[l]={ix(i+1,j,k,r),ix(i-1,j,k,r),ix(i,j+1,k,r+i),ix(i,j-1,k,r-i),ix(i,j,k+1,r),ix(i,j,k-1,r)};
            auto init=[&](double t){
                double W=g*(w-v*t);
                return atoi(argv[6])*exp(-.5*a*(R+W*W))*(t==0?u0[k]:u1[k])+
                    eps*exp(-.5*(b*R+a*W*W))*cos(B*r+F*g*(t-v*w)-.5*B*x*y);
            };
            u[l]=init(0);p[l]=init(-dt);core[l/5]=R;
        }
    }
 }
 cout<<setprecision(16);
 double X=0,Y=0;
 for(int t=0;t<=T;t++){
    for(int l=0;l<5*L;l++){
        double s=0;for(int j:links[l])s+=u[j];
        f[l]=2*u[l]-p[l]+dt*dt*(s+(-7+.1*log(max(u[l]*u[l],1e-100)))*u[l]);
    }
    if(t%div==0){
       C energy=0,neutral=0,tag=0;
       double H=0,tagmass=0;
       vector<double> z(L);
       for(int k=0;k<n;k++){
         double e=0,q=0,h=0;
         for(int l=5*k*m*m;l<5*(k+1)*m*m;l+=5){
            double A=0,P=0,D=0;
            for(int r=l;r<l+5;r++){
                double val=u[r]*u[r],vel=(f[r]-p[r])/(2*dt);
                A+=u[r];P+=vel;
                D+=val+vel*vel;
                e+=vel*vel+val*(1.1-.1*log(max(val,1e-100)));
                for(int j:links[r])e+=.5*(u[j]-u[r])*(u[j]-u[r]);
            }
            double mean=(A*A+P*P)/5;
            q+=mean;h+=D-mean;z[l/5]=D-mean;
         }
         C ph=polar(1.,5*B*k/n);
         energy+=ph*e;neutral+=ph*q;tag+=ph*h;
         H+=e;tagmass+=h;
       }
       X+=remainder(n*arg(energy)/(5*B)-X,n);
       Y+=remainder(n*arg(neutral)/(5*B)-Y,n);
       double Z=X+remainder(n*arg(tag)/(5*B)-X,n),inside=0;
       for(int l=0;l<L;l++)if(core[l]+pow(remainder(l/(m*m)-X,n),2)<25.000000001)inside+=z[l];
       cout<<t/div<<" "<<X<<" "<<Y<<" "<<Z<<" "<<H<<" "<<inside/tagmass;
       for(double pos:{X,Y,Z}){
          C a0=0,a1=0;
          int j=floor(pos);
          for(int s=-1;s<=2;s++){
             double w=1;
             for(int i=-1;i<=2;i++)if(i!=s)w*=(pos-j-i)/(s-i);
             for(int r=0;r<5;r++){
                int l=ix(0,0,j+s,r);
                a0+=w*C(u[l],-(f[l]-p[l])/(2*dt*sqrt(1.3)))/5.;
                a1+=w*u[l]*root[r]/(2.5*eps);
             }
          }
          cout<<" "<<arg(a0)<<" "<<abs(a0)<<" "<<arg(a1)<<" "<<abs(a1);
       }
       cout<<"\n";
    }
    u.swap(p);u.swap(f);
 }
}
"""
cases0=[(20,v,5,.01) for v in (0,.2,.4,.6)]+[(20,v,10,.01) for v in (0,.4)]+[(20,v,5,.001) for v in (0,.4)]
cases=[(*p,1,1) for p in cases0]+[(m,v,5,.01,ratio,carrier) for m,ratio,carrier in [(30,1,1),(20,.8,1),(20,1,0)] for v in (0,.4)]+[(20,v,5,.01,1,1) for v in (-.4,.5)]
def simulate(p):
    text=subprocess.check_output([exe,*map(str,p)],text=True)
    rows=[list(map(float,row.split())) for row in text.splitlines()]
    print(p,rows[-1][:6],flush=True)
    return rows
with tempfile.TemporaryDirectory() as d:
    exe=d+'/real'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-x','c++','-','-o',exe],input=src,text=True,check=True)
    with ThreadPoolExecutor(3) as pool:data=dict(zip(cases,pool.map(simulate,cases)))
def slope(t,y):
    mt=sum(t)/len(t)
    return sum((x-mt)*v for x,v in zip(t,y))/sum((x-mt)**2 for x in t)
def unwrap(rows,index):
    p=[0.]
    for a,b in zip(rows,rows[1:]):p.append(p[-1]+math.remainder(b[index]-a[index],math.tau))
    return p
def analyze(rows,rest,k,start):
    x=[a[1+k] for a in rows]
    speeds=[b-a for a,b in zip(x,x[1:])]
    avg=(x[-1]-x[start])/(120-start)
    proper=[0.]
    for v in speeds:proper.append(proper[-1]+math.sqrt(max(0,1-v*v)))
    t=list(range(121))[start:]
    tau=proper[start:]
    result=dict(v=avg,nominal_rate=math.sqrt(max(0,1-avg*avg)),max_speed=max(map(abs,speeds)),
                proper_rate=(tau[-1]-tau[0])/(120-start))
    for name,index in [('carrier',6+4*k),('tag',8+4*k)]:
        p=unwrap(rows,index)[start:]
        q=unwrap(rest,index)[start:]
        w=slope(t,q)
        wt=slope(t,p)
        err=[(y-p[0])-w*(z-tau[0]) for y,z in zip(p,tau)]
        result[name]=dict(rest=w,moving=wt,ratio=wt/w,endpoint_ratio=(p[-1]-p[0])/(q[-1]-q[0]),
            proper_fit=slope(tau,p)/w-1,last_error_rad=err[-1],max_error_rad=max(map(abs,err)),
            min_amplitude=min(a[index+1] for a in rows[start:]),max_increment=max(abs(y-x) for x,y in zip(p,p[1:])))
    return result
out=[]
for cfg,r in data.items():
    m,v,div,eps,ratio,carrier=cfg
    rest=data[m,0,div,eps,ratio,carrier]
    obj=dict(case=cfg,relative_energy_change=max(abs(a[4]/r[0][4]-1) for a in r),min_core=min(a[5] for a in r),
        max_gap=max(abs(a[1]-a[3]) for a in r),samples=r[::10])
    for k,label in enumerate(('energy','neutral_center','tag_center')):
        obj[label]=analyze(r,rest,k,0)
    obj['late']=analyze(r,rest,0,60)
    e=obj['energy']
    print(cfg,'v',round(e['v'],6),'P',round(e['proper_rate'],6),'core',round(obj['min_core'],5),'gap',round(obj['max_gap'],4),*(tuple(round(e[z][key],6) for key in ('ratio','proper_fit','max_error_rad','min_amplitude')) for z in ('carrier','tag')))
    out.append(obj)
assert abs(data[cases[2]][-1][2]-44.7724030476)<.001
assert out[2]['min_core']>.96 and out[3]['min_core']<.55
Path(__file__).with_name('results.json').write_text(json.dumps(dict(sample_fields='t X_energy X_neutral X_tag H core then [neutral_phase neutral_amplitude tag_phase tag_amplitude] for each center',runs=out),indent=2)+'\n')
