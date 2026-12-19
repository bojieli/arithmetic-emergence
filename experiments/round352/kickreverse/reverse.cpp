// Three-dimensional axisymmetric scalar fields, unit long-wave speed.
#include <iostream>
#include <fstream>
#include <vector>
#include <algorithm>
#include <cmath>
#include <iomanip>
#include <cstdlib>
#include <complex>
using namespace std;
struct Phi {
 double a,b,c;
 Phi operator+(const Phi &y)const{return {a+y.a,b+y.b,c+y.c};}
 Phi operator-(const Phi &y)const{return {a-y.a,b-y.b,c-y.c};}
 Phi operator*(double z)const{return {a*z,b*z,c*z};}
 double dot(const Phi &y)const{return a*y.a+b*y.b+c*y.c;}
 double norm()const{return dot(*this);}
};
constexpr double pi=3.14159265358979323846;
int main(int argc,char**argv){
 int D=atoi(argv[1]);double h=1./D,amp=atof(argv[2]),g=atof(argv[3]),omega=atof(argv[4]);int end=atoi(argv[5]),extra=atoi(argv[6]);
 double carrier=atof(argv[7]),width=atof(argv[8]),Rbeam=atof(argv[9]),start=atof(argv[10]),dilation=atof(argv[11]);
 int cadence=ceil(1.25*D)*atoi(argv[12]),T=end*2*cadence;double dt=.5/cadence;
 int R=(44+extra)*D,Z0=(48+extra)*D,Z=Z0+(98+extra)*D+1,N=R*Z;
 vector<Phi>u(N),old(N);vector<double>rho(N),profile;
 double f;while(cin>>f)profile.push_back(f);if(profile.size()<15000)abort();
 auto pulse=[](double x,double W,int n){
    if(abs(x)>=W)return pair<double,double>{0,0};
    double y=pi*x/(2*W),v=cos(y);return pair<double,double>{pow(v,n),-pi*n/(2*W)*pow(v,n-1)*sin(y)};
 };
 for(int i=0;i<R;i++)for(int j=0;j<Z;j++){
    int k=i*Z+j;double r=(i+.5)*h,z=(j-Z0)*h;
    double rr=hypot(r,z)*400/dilation;int p=int(rr);
    double x=p+1<int(profile.size())?(profile[p]+(rr-p)*(profile[p+1]-profile[p]))/pow(dilation,1.5):0;
    double t=z+start;
    auto [w,d]=pulse(t,width,4);double y=pulse(r,Rbeam,4).first*amp;
    u[k]={x,0,y*w*cos(carrier*t)};
    old[k]={0,-omega*x,y*(carrier*w*sin(carrier*t)-d*cos(carrier*t))};
    /* double dist=h*min({R-1-i,j,Z-1-j});
    double damping=dist>=12?0:1.2*pow(1-dist/12,3);
    absorb[k]=1/(1+dt*damping); */
 }
 u.shrink_to_fit();
 vector<Phi>initial=u,initvel=old,turn,turnold;
 double zc=0,zturn=0;
 for(int run=-1;run<=6;run++){
   if(run>=0){u=turn; old=turnold;zc=zturn;}
   if(run==6)for(int k=0;k<N;k++){u[k].b*=-1;old[k].b*=-1;}
 cout<<setprecision(15);
 for(int n=(run<0?0:T/2);n<=(run<0?T/2:T);n++){
   bool reverse=n==T/2 && run>=0;
   if(n==T/2 && run<0){turn=u;turnold=old;}
   double ea=0,eb=0,sa=0,sb=0,flip=0,total=0;
   bool sample=n%cadence==0;
   double Q=0,M=0,E=0,P=0,beam=0,core=0,Pcore=0,Ecore=0;
   for(int i=0;i<R-1;i++){
     double r=(i+.5)*h,wt=2*pi*r*h*h,ar=1+1./(2*i+1),al=2-ar;
     for(int j=1;j<Z-1;j++){
        int k=i*Z+j;
        Phi a=u[k],d=u[k+1]-a,l=a-u[k-1],b=u[k+Z]-a,lo=a-u[i?k-Z:k];
        double m=a.a*a.a+a.b*a.b,force=1+m*(-2+.9*m)+g*a.c*a.c;
        Phi pot={force*a.a,force*a.b,g*m*a.c};
        Phi rhs=(d-l+b*ar-lo*al)*(1/(h*h))-pot;
        Phi next=n? a+((a-old[k])+rhs*(dt*dt)) : a+old[k]*dt+rhs*(dt*dt*.5);
        if(reverse){
           double z=(j-Z0)*h;
           if(run!=2 && run!=3){swap(next.a,old[k].a);swap(next.b,old[k].b);}
           int radius=run==4?10:20;
           bool invert=run==0 || run==2 || run==6 || ((run==4 || run==5) && r*r+(z-zc)*(z-zc)<radius*radius);
           if(invert)swap(next.c,old[k].c);
           double e=wt*pow(next.c-old[k].c,2);total+=e;if(invert)flip+=e;
        }
        if(sample){
          Phi vel=n?(next-old[k])*(.5/dt):old[k];double z=(j-Z0)*h;
          if(n==T){
             Phi X=initial[k],V=initvel[k];
             if(run==6){X.b*=-1;V.b*=-1;}
             Phi x=a-X,v=vel+V;
             ea+=wt*(x.a*x.a+x.b*x.b+v.a*v.a+v.b*v.b);
             eb+=wt*(x.c*x.c+v.c*v.c);
             sa+=wt*(X.a*X.a+X.b*X.b+V.a*V.a+V.b*V.b);
             sb+=wt*(X.c*X.c+V.c*V.c);
          }
          double charge=wt*(a.b*vel.a-a.a*vel.b);
          rho[k]=charge;Q+=charge;M+=charge*z;
          double momentum=-wt*vel.dot(d+l)*(.5/h);
          double en=.5*wt*(vel.norm()+(d.norm()+ar*b.norm()+(j==1?l.norm():0.))/(h*h)+m*(1-m+.3*m*m)+g*m*a.c*a.c);
          P+=momentum;E+=en;
          beam+=.5*wt*(vel.c*vel.c+(d.c*d.c+ar*b.c*b.c+(j==1?l.c*l.c:0.))/(h*h)+g*m*a.c*a.c);
          if(r*r+(zc-z)*(zc-z)<100){core+=charge;Pcore+=momentum;Ecore+=en;}
        }
        old[k]=next;
     }
   }
   if(sample){
     // Taper charge weight smoothly to zero from radius 9 to 10.
     double R2=0,local=0;
     for(int pass=0;pass<5;pass++){
       double mass=0,mom=0;R2=0;
       int j0=Z0+lround(zc/h);
       if(j0-10*D<1||j0+10*D>=Z-1)abort();
       for(int i=0;i<10*D;i++)for(int j=j0-10*D;j<=j0+10*D;j++){
           double r=(i+.5)*h,z=(j-Z0)*h,s=r*r+(z-zc)*(z-zc);
           if(s>=100)continue;
           double w=rho[i*Z+j]*(s<=81?1:.5+.5*cos(pi*(sqrt(s)-9)));
           mass+=w;mom+=w*z;R2+=w*s;
       }
       zc=mom/mass;local=mass;
     }
     int j0=Z0+floor(zc/h);Phi signal{};
     for(int j=-1;j<=2;j++){
        double w=1;for(int t=-1;t<=2;t++)if(t!=j)w*=(zc/h+Z0-j0-t)/(j-t);
        signal=signal+(u[j0+j]*9-u[Z+j0+j])*(w/8);
     }
     double peak=hypot(signal.a,signal.b);
     if(run<0&&n==T/2)zturn=zc;
     cout<<run<<" "<<(n==T?sqrt(ea/sa):0)<<" "<<(n==T?sqrt(eb/sb):0)<<" "<<(reverse?flip/total:0)<<" "<<n*dt<<" "<<zc<<" "<<atan2(signal.b,signal.a)<<" "<<peak<<" "<<Q<<" "<<local<<" "<<sqrt(R2/local)<<" "<<M/Q<<" "<<E<<" "<<P<<" "<<beam<<" "<<Ecore<<" "<<Pcore<<"\n";
     if(!isfinite(E)||peak<.01)return 2;
   }
   for(int i=0;i<R;i++){old[i*Z]={};old[(i+1)*Z-1]={};}
   swap(old,u);
 }
}

}
