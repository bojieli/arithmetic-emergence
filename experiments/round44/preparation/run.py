"""Preparation dependence. Adapted from round43/sameobject, C++17 and Python 3."""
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
    int mode=atoi(argv[7]);
    u0[k]=osc(mode?0:-g*v*w);u1[k]=osc(mode?-dt:g*(-dt-v*w));
    for(int i=0;i<m;i++)for(int j=0;j<m;j++){
        double x=remainder(i,m),y=remainder(j,m),R=x*x+y*y;
        for(int r=0;r<5;r++){
            int l=ix(i,j,k,r);
            links[l]={ix(i+1,j,k,r),ix(i-1,j,k,r),ix(i,j+1,k,r+i),ix(i,j-1,k,r-i),ix(i,j,k+1,r),ix(i,j,k-1,r)};
            auto init=[&](double t){
                double W=mode?w:g*(w-v*t);
                return atoi(argv[6])*exp(-.5*a*(R+W*W))*(t==0?u0[k]:u1[k])+
                    eps*exp(-.5*(b*R+a*W*W))*cos(B*r+F*(mode?t:g*(t-v*w))-.5*B*x*y);
            };
            u[l]=init(0);p[l]=init(-dt);core[l/5]=R;
        }
    }
 }
 // Build the two boosted slices directly from an independently evolved rest packet.
 int order=atoi(argv[7]);
 if(order && v){
    vector<double> tgt[2]={vector<double>(5*L),vector<double>(5*L)};
    auto weight=[&](int j,double x){
        int start=floor(x)-order/2+1;
        if(j<start||j>=start+order)return 0.;
        double a=1;
        for(int i=start;i<start+order;i++)if(i!=j)a*=(x-i)/(j-i);
        return a;
    };
    for(int sign:{1,-1}){
        vector<double> prev=p,now=u;
        if(sign<0)swap(prev,now);
        for(int step=(sign<0);step<=ceil(g*(1+v*60*div))+order;step++){
            for(int j=0;j<2;j++)for(int k=0;k<n;k++){
                double w=remainder(k,n),S=g*(-j-v*w*div),W=g*(w+v*j*dt);
                double a=weight(sign*step,S);
                if(!a||abs(W)>55)continue;
                int start=floor(W)-order/2+1;
                for(int q=start;q<start+order;q++){
                    double b=a*weight(q,W);
                    for(int l=0;l<5*m*m;l++)tgt[j][5*m*m*k+l]+=b*now[5*m*m*((q+n)%n)+l];
                }
            }
            for(int l=0;l<5*L;l++){
                double s=0;for(int j:links[l])s+=now[j];
                f[l]=2*now[l]-prev[l]+dt*dt*(s+(-7+.1*log(max(now[l]*now[l],1e-100)))*now[l]);
            }
            prev.swap(now);now.swap(f);
        }
    }
    u.swap(tgt[0]);p.swap(tgt[1]);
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
def case(v,o): return (20,v,5,.01,1,1,o)
cases=[case(0,0)]+[case(v,o) for o in (0,4,6,8) for v in (.4,.435)]
def simulate(p):
    text=subprocess.check_output([exe,*map(str,p)],text=True)
    rows=[list(map(float,row.split())) for row in text.splitlines()]
    print(p,rows[-1][:6],flush=True)
    return rows
with tempfile.TemporaryDirectory() as d:
    exe=d+'/real'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-x','c++','-','-o',exe],input=src,text=True,check=True)
    with ThreadPoolExecutor(3) as pool:
        data=dict(zip(cases,pool.map(simulate,cases)))
        def speed(v,o):
            r=data[case(v,o)]
            return (r[-1][1]-r[0][1])/120
        bracket={o:(.4,.435) for o in (0,6)}
        for _ in range(2):
            extra=[]
            for o,(a,b) in bracket.items():
                c=a+(.4-speed(a,o))*(b-a)/(speed(b,o)-speed(a,o))
                extra.append(case(c,o))
                bracket[o]=(b,c)
            data.update(zip(extra,pool.map(simulate,extra)))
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
    m,v,div,eps,ratio,carrier,order=cfg
    rest=data[case(0,0)]
    obj=dict(case=cfg,relative_energy_change=max(abs(a[4]/r[0][4]-1) for a in r),min_core=min(a[5] for a in r),
        max_gap=max(abs(a[1]-a[3]) for a in r),samples=r[::10])
    for k,label in enumerate(('energy','neutral_center','tag_center')):
        obj[label]=analyze(r,rest,k,0)
    obj['late']=analyze(r,rest,0,60)
    e=obj['energy']
    obj['H_ratio']=r[0][4]/rest[0][4]
    obj['H_mean_ratio']=sum(a[4] for a in r)/sum(a[4] for a in rest)
    obj['H_mean_gamma_residual']=obj['H_mean_ratio']*e['nominal_rate']-1
    obj['H_gamma_residual']=obj['H_ratio']*e['nominal_rate']-1
    obj['H_end_fraction']=r[-1][4]/r[0][4]-1
    for z in (e,obj['late']):
        z['differential']=z['tag']['ratio']-z['carrier']['ratio']
        for q in ('tag','carrier'):z[q]['residual']=z[q]['ratio']-z['proper_rate']
    print(v,order,*(round(x,7) for x in (e['v'],e['proper_rate'],e['carrier']['ratio'],e['tag']['ratio'],e['differential'],obj['late']['differential'],obj['H_gamma_residual'],obj['relative_energy_change'],obj['min_core'])))
    out.append(obj)
assert abs(out[1]['energy']['v']-.37298)<1e-5
assert all(abs(o['energy']['v']-.4)<.0001 for o in out[-2:])
assert abs(out[5]['energy']['tag']['ratio']-out[7]['energy']['tag']['ratio'])<.000003
assert all(abs(o['energy']['differential'])>.001 for o in out[-2:])
Path(__file__).with_name('results.json').write_text(json.dumps(dict(sample_fields='t X_energy X_neutral X_tag H core then [neutral_phase neutral_amplitude tag_phase tag_amplitude] for each center',runs=out),indent=2)+'\n')
