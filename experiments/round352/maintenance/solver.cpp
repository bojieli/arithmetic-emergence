#include <algorithm>
#include <cmath>
#include <complex>
#include <fstream>
#include <cstdio>
#include <cassert>
#include <vector>
using namespace std;
using Z=complex<double>;using Vec=vector<double>;
struct Profile{
 double N,mu,K,E;Vec r,a,b;
 bool read(istream& f){
  int n;if(!(f>>N>>n>>mu>>K>>E))return false;
  r.resize(n);a.resize(n);b.resize(n);for(int j=0;j<n;j++){f>>r[j]>>a[j]>>b[j];assert(f&&r[j]>0&&(j==0||r[j]>r[j-1]));}return true;
 }
 double get(double x,const Vec&v)const{
  int i=upper_bound(r.begin(),r.end(),x)-r.begin()-1;
  assert(i+2<(int)r.size());if(i<1)return v.front();
  double z=log(x/r[i])/.005;
  return v[i-1]*(-z*(z-1)*(z-2)/6)+v[i]*((z+1)*(z-1)*(z-2)/2)-v[i+1]*((z+1)*z*(z-2)/2)+v[i+2]*((z+1)*z*(z-1)/6);
 }
};
// Interpolation and split-step conventions from R126/dynamic.
int main(int argc,char**argv){
    assert(argc==8||argc==9);
    bool strong=argc==9;
    int arm=atoi(argv[1]),period=atoi(argv[2]),cycles=atoi(argv[3]);
    double h=atof(argv[4]),dt=atof(argv[5]),R=atof(argv[6]),T=atof(argv[7]);
    int n=lround(R/h),nt=lround(T/dt),stride=lround(4/dt);
    double ratio=dt/h;
    Profile p;ifstream inp("profile.txt");assert(p.read(inp)&&p.N==1);
    Vec v(n+1),past(n+1),next(n+1),f(n+1),base(n+1),ir(n+1),pulse(n+1),hole(n+1);
    vector<Z> u(n+1),work(n+1),upper(n+1),inv(n+1),phase(n+1);
    Z off(0,-dt/(2*h*h)),diag=1.-2.*off;
    double M=0;
    for(int i=1;i<=n;i++){
        double r=i*h;ir[i]=1/r;
        v[i]=r*p.get(r,p.b);base[i]=i<n?r*p.get(r,p.a):0;M+=h*base[i]*base[i];
        inv[i]=1./(diag-off*upper[i-1]);upper[i]=off*inv[i];
        double q=exp(-r*r/36);hole[i]=sqrt(1-(strong?.50:.25)*q);pulse[i]=r*q;
        phase[i]=polar(1.,.5*dt*v[i]*ir[i]);
    }
    for(int i=1;i<n;i++){base[i]/=sqrt(M);u[i]=base[i];}
    auto force=[&](int i){
        double q=v[i]*ir[i];
        return norm(u[i])*ir[i]-v[i]*q*q*q*q;
    };
    for(int i=1;i<=n;i++)past[i]=v[i]+.5*dt*dt*(force(i)+(v[i-1]+v[i==n?i-1:i+1]-2*v[i])/(h*h));
    auto accel=[&](){
        for(int i=1;i<n;i++)next[i]=2*v[i]-past[i]+ratio*ratio*(v[i+1]+v[i-1]-2*v[i])+dt*dt*force(i);
        next[n]=v[n-1]+(ratio-1)/(ratio+1)*(next[n-1]-v[n]);
    };
    double flux=0,last=0,spent=0;
    puts("t code action core overlap distance energy flux kinetic scalar_velocity interaction spent");
    auto report=[&](int t,int code){
        double K=0,G=0,P=0,V=0,F=0,m=0,core=0,dist=0;Z z=0;
        for(int i=1;i<=n;i++){
            double q=v[i]*ir[i],vel=(next[i]-past[i])/(2*dt),w=i<n?1:.5,d=norm(u[i]);
            K+=norm(u[i]-u[i-1])/h;G+=.5*pow(v[i]-v[i-1],2)/h;
            P+=w*h*v[i]*v[i]*q*q*q*q/6;V-=h*q*d;F+=.5*w*h*vel*vel;
            m+=d*h;z+=u[i]*base[i]*h;dist+=h*abs(d-base[i]*base[i]);
            core+=d*h*(i*h<25?1:i*h==25?.5:0);
        }
        printf("%d %d %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g\n",t,code,m,core,norm(z),dist,K+G+P+V+F,flux,K,F,V,spent);
        return m;
    };
    for(int t=0;t<=nt;t++){
        accel();
        double vr=(v[n]-v[n-1]+.5*((next[n]-2*v[n]+past[n])/(ratio*ratio)-h*h*force(n)))/h;
        double out=-vr*(next[n]-past[n])/(2*dt);
        if(t)flux+=.5*dt*(out+last);
        last=out;
        if(t%stride==0){
            int time=lround(t*dt);
            double m=report(time,0);
            if(time<cycles*period&&arm>1&&(time%period==0||(arm>=3&&time%period==16))){
                bool inj=time%period!=0;
                double gain=1,amp=0;
                if(inj&&arm==3){
                    double cross=0,Q=0;
                    for(int i=1;i<n;i++){cross+=h*pulse[i]*(next[i]-past[i])/(2*dt);Q+=h*pulse[i]*pulse[i];}
                    amp=(sqrt(cross*cross+.002*Q)-cross)/Q;
                }
                if(inj&&arm>=4){
                    double add=max(0.,min(1-m,(arm==4?(strong?.65:.5):.12)-spent));
                    gain=sqrt(1+add/m);spent+=add;
                }
                for(int i=1;i<n;i++){
                    double old=norm(u[i]);
                    u[i]*=inj?gain:hole[i];
                    // Keep centered v_t unchanged except the declared velocity kick.
                    past[i]+=.5*dt*dt*(norm(u[i])-old)*ir[i]-dt*amp*pulse[i];
                }
                accel();
                report(time,inj?2:1);
            }
        }
        if(t==nt)break;
        for(int i=1;i<n;i++){
            u[i]*=phase[i];work[i]=(u[i]-off*work[i-1])*inv[i];
        }
        for(int i=n-1;i>=1;i--){
            work[i]-=upper[i]*work[i+1];
            phase[i]=polar(1.,.5*dt*next[i]*ir[i]);
            u[i]=(2.*work[i]-u[i])*phase[i];
        }
        past.swap(v);v.swap(next);
    }
}
