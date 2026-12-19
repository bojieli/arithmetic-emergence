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
 int m=atoi(argv[1]),scale=atoi(argv[7]),n=121*scale,div=atoi(argv[3]),T=100*div,L=m*m*n;
 double v=atof(argv[2]),eps=atof(argv[4]),dt=1./div,B=2*acos(-1.)/5,a=.1,g=1/sqrt(1-v*v),b=hypot(a,B/2),F=sqrt(1+2*b+a)*atof(argv[5]);
 vector<double> u(5*L),p(5*L),f(5*L),u0(n),u1(n),core(L);
 vector<array<int,6>> links(5*L);
 auto ix=[&](int i,int j,int w,int r){return (((w+n)%n*m+(i+m)%m)*m+(j+m)%m)*5+(r+2*m)%5;};
 C root[5];for(int r=0;r<5;r++)root[r]=polar(1.,-B*r);
 for(int k=0;k<n;k++){
    double w=remainder(k,n)/scale;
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
        s+=(scale*scale-1)*(u[links[l][4]]+u[links[l][5]]-2*u[l]);
        f[l]=2*u[l]-p[l]+dt*dt*(s+(-7+.1*log(max(u[l]*u[l],1e-100)))*u[l]);
    }
    if(true){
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
                for(int edge=0;edge<6;edge++){int j=links[r][edge];e+=.5*(edge<4?1:scale*scale)*(u[j]-u[r])*(u[j]-u[r]);}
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
       for(int l=0;l<L;l++)if(core[l]+pow(remainder(l/(m*m)-X,n)/scale,2)<25.000000001)inside+=z[l];
       cout<<t*dt<<" "<<X/scale<<" "<<Z/scale;
       for(double pos:{X,Z,v*t*dt*scale}){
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
          cout<<" "<<a0.real()<<" "<<a1.real();
       }
       cout<<"\n";
    }
    u.swap(p);u.swap(f);
 }
}
"""
cases=[(20,v,d,.01,1,1,s) for s,d in [(4,20),(3,15),(2,10),(1,10),(1,5)] for v in (0.,.4)]
def simulate(p):
    buf=subprocess.check_output([exe,*map(str,p)],text=True)
    return [list(map(float,row.split())) for row in buf.splitlines()]
with tempfile.TemporaryDirectory() as d:
    exe=d+'/real'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-x','c++','-','-o',exe],input=src,text=True,check=True)
    with ThreadPoolExecutor(4) as pool:data=dict(zip(cases,pool.map(simulate,cases)))
def events(rows,col):
    E=[]
    for x,y in zip(rows,rows[1:]):
        if x[col]*y[col]<0:
            E.append(dict(left=x[0],right=y[0],before=x[col],after=y[col],time=x[0]+(y[0]-x[0])*x[col]/(x[col]-y[col])))
    return E
def compare(rows,k):
    A,B=[events(rows,j) for j in (k,k+1)]
    def pair(i,j):
        x,y=A[i-1],B[j-1]
        return dict(i=i,j=j,tag_minus_carrier=y['time']-x['time'],bracket=[y['left']-x['right'],y['right']-x['left']])
    return dict(counts=[len(A),len(B)],carrier=A[27],tag=B[34],test=pair(28,35),
                near=[pair(i,j) for i in range(1,len(A)+1) for j in range(1,len(B)+1) if abs(A[i-1]['time']-B[j-1]['time'])<1.0])
results=[]
for p,r in data.items():
    obs={k:compare(r,c) for k,c in [('energy',3),('tag',5),('nominal',7)]}
    obs['whole_time']=compare(r[::p[2]],3)
    obs['offset']=compare(r[p[2]//2::p[2]],3)
    print(p,obs['energy']['test'],[x['test']['tag_minus_carrier'] for x in obs.values()],flush=True)
    results.append(dict(cfg=p,readings=obs))
Path(__file__).with_name('results.json').write_text(json.dumps(results,indent=2,allow_nan=False)+'\n')
for rest,moving in zip(results[::2],results[1::2]):
    a,b=[r['readings']['energy'] for r in (rest,moving)]
    p,q=[row['test']['tag_minus_carrier'] for row in (a,b)]
    assert p<0 and (q>0)==(rest['cfg'][-1]==1 and rest['cfg'][2]==10)
    for x in (a,b):
        for label in ('tag','carrier'):
            assert x[label]['before']*x[label]['after']<0
