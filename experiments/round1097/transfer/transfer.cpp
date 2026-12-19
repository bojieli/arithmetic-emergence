#include <cmath>
#include <cstdio>
#include <array>
#include <vector>
#include <algorithm>
#include <cassert>
#include <cstdlib>
using namespace std;
constexpr int C=125;
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=atof(argv[2]),T=atof(argv[3]),start=atof(argv[4]);
 int l=atoi(argv[5]),freewave=atoi(argv[6]),N=lround((atof(argv[7])+400)/h),n=N+4;
 int id[C][5];double w[5],buf[801];
 vector<double>u(C*n),v(C*n),q(C*n),x(C*n),y(C*n),z(C*n),ir(n),sig(n),inv(n),pot(n),pol(250);
 assert(fread(id,sizeof(id),1,stdin)==1&&fread(w,8,5,stdin)==5);
 for(auto p:{u.data(),v.data()})for(int c=0;c<C;c++){
  assert(fread(buf,8,801,stdin)==801);
  for(int i=0;i*h<=800;i++)p[c*n+i]=buf[lround(i*h)];
 }
 assert(w[0]==.5&&w[1]==-.125);
 for(int i=1;i<=N;i++){
    double r=i*h;ir[i]=1/r;sig[i]=atof(argv[8])*dt*pow(max(0.,(r-atof(argv[7]))/400),3);
    inv[i]=1/(1+sig[i]);pot[i]=l*(l+1)/(r*r);
 }
 if(l==4){FILE*f=fopen(argv[9],"rb");assert(f&&fread(pol.data(),8,250,f)==250);fclose(f);}
 const double ih=1/(12*h*h),d2=dt*dt,wt=4*acos(-1.)*h/C;
 int first=lround(start/dt);
 int parity=(l%2)?1:-1;
 for(int it=0;it<=lround(T/dt);it++){
    bool tangent=it>=first&&l>0,init=it==first;
    bool read=it%lround(50/dt)==0;
    if(tangent&&it%lround(2/dt)==0&&l==4){
        double wave[12]={};
        for(int i=0;i<6;i++)for(int c=0;c<C;c++){
            int j=c*n+int((40+i*40)/h);
            wave[i]+=pol[c]*x[j];
            wave[i+6]+=pol[c]*u[j];
        }
        fwrite(wave,8,12,stderr);
    }
    double E[3]={},b2=0,prod=0,grad=0,an[3]={},neut=0;
    for(int c=0;c<C;c++){
        int j=c*n;
        u[j+N+1]=u[j+N];u[j+N+2]=u[j+N-1];
        if(tangent&&init){
            auto deriv=[&](const vector<double>&a,int i){
                return (8*(a[j+i+1]-a[j+i-1])+(i==1?-a[j+1]:a[j+i-2])-a[j+i+2])/(12*h)-a[j+i]*ir[i];
            };
            for(int i=1;i*h<260;i++){
                double r=i*h,f=exp(-pow(r/150,8)),d=l==2?r/30:1;
                if(l==4){
                    double amp=r*pow(r/30,4)*exp(-.5*r*r/(25*25));
                    x[j+i]=amp*pol[c];y[j+i]=x[j+i]-dt*amp*pol[125+c];
                }else{
                    x[j+i]=deriv(u,i)*f*d;
                    y[j+i]=deriv(v,i)*f*d;
                }
            }
        }
        if(tangent){
            x[j+N+1]=x[j+N];x[j+N+2]=x[j+N-1];
            for(int i=1;i<=N;i++)z[j+i]=x[j+i]*(freewave?1.:1+u[j+i]*ir[i]);
        }
        for(int i=1;i<=N;i++)q[j+i]=u[j+i]*(2+u[j+i]*ir[i]);
    }
    for(int c=0;c<C;c++){
        int j=c*n;auto a=u.data()+j,p=v.data()+j,d=x.data()+j,e=y.data()+j;
        auto diff=[&](const vector<double>&A,int i){
            return .125*(4*A[j+i]-A[id[c][1]*n+i]-A[id[c][2]*n+i]-A[id[c][3]*n+i]-A[id[c][4]*n+i]);};
        auto step=[&](int i){
            double g=diff(q,i),F=1+a[i]*ir[i],r2=i==1?-a[1]:a[i-2];
            double acc=ih*(16*(a[i-1]+a[i+1])-30*a[i]-r2-a[i+2])-.5*F*g;
            double ac=0;
            if(tangent){
                double d2m=i==1?parity*d[1]:d[i-2];
                double force=freewave?diff(z,i):F*diff(z,i)+.5*d[i]*ir[i]*g;
                ac=ih*(16*(d[i-1]+d[i+1])-30*d[i]-d2m-d[i+2])-pot[i]*d[i]-force;
            }
            if(read&&i*h<=300){
                double velocity=it?(a[i]-p[i])/dt+.5*dt*acc:p[i];
                double dr=(8*(a[i+1]-a[i-1])+r2-a[i+2])/(12*h)-a[i]*ir[i];
                double energy=wt*(.5*(velocity*velocity+dr*dr)+.125*q[j+i]*g);
                double speed=(d[i]-e[i])/dt+.5*dt*ac;
                if(init&&l==4)speed-=.5*dt*ac;
                double norm=wt*(d[i]*d[i]+6.25*speed*speed);
                for(int k=0;k<3;k++){
                    if(i*h<=50*(k+1))E[k]+=energy;
                    if(i*h<=(k==2?300:50*(k+1)))an[k]+=norm;
                }
                if(i*h<=100){
                    prod+=wt*d[i]*dr;grad+=wt*dr*dr;b2+=wt*d[i]*d[i];
                }
            }
            if(init&&l==4)e[i]+=.5*d2*ac;
            if(tangent)e[i]=(2*d[i]-(1-sig[i])*e[i]+d2*ac)*inv[i];
            p[i]=it?(2*a[i]-(1-sig[i])*p[i]+d2*acc)*inv[i]:a[i]+dt*(p[i]+.5*dt*acc);
        };
        step(1);for(int i=2;i<=N;i++)step(i);
    }
    if(read){
        printf("%.2f %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g\n",it*dt,E[0],E[1],E[2],sqrt(an[0]),sqrt(an[1]),sqrt(an[2]),prod/sqrt(max(1e-90,b2*grad)),sqrt(grad));fflush(stdout);
        assert(isfinite(an[2])&&isfinite(E[2]));
    }
    u.swap(v);if(tangent)x.swap(y);
 }
}
