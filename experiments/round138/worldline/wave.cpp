#include <array>
#include <complex>
#include <cmath>
#include <vector>
#include <iostream>
#include <iomanip>
#include <algorithm>
using namespace std;
using Z=complex<double>;
constexpr double K=.20890894205034952,C=12*(1+K),tau=6.283185307179586476925;
const double r=1+.04*(.2*log(84.79318771573914)-.8),g[]={1,r,r,1};
int N,D,L; double dt,e,k,h,R,amp,peak=0,neutral=0;
using Row=array<double,25>;
using Mean=array<double,5>;
using Mode=array<Z,25>;
struct Pilot {
 Mode psi; double norm2=0,lambda,wave; Z quad;
 Pilot(int n,double p):wave(p){
   Mean a{1,1,1,1,1};
   for(int t=0;t<300;t++){
     Mean b;
     for(int i=0;i<5;i++) b[i]=(4+2*cos(tau*n*i/5))*a[i]+a[(i+1)%5]+a[(i+4)%5];
     lambda=8-b[0]; for(int i=0;i<5;i++)a[i]=b[i]/b[0];
   }
   for(int i=0;i<25;i++){psi[i]=polar(a[i/5],tau*n*(i%5)/5);norm2+=norm(psi[i]);}
   double lam=K*(lambda+4*pow(sin(p*dt*.5),2))+4*h/e/e*pow(sin(2.5*p*dt),2);
   auto tick=[&](double u,double v){
     for(int j=0;j<4;j++){
       double f=g[j],z=g[(j+1)%4];
       v-=dt*f*f*lam*u*(j?1:.5);u+=dt*v/(f*z);
     }
     v-=dt*.5*lam*u;
     return Z(u,v);
   };
   Z a0=tick(1,0),b0=tick(0,1);
   double ct=.5*(real(a0)+imag(b0));quad=(polar(1.,-acos(ct))-real(a0))/real(b0);
 }
};
double env(double x,int shape){
  if(abs(x)>=R)return 0;
  return shape?pow(cos(tau*x/(4*R)),4):pow(1-pow(x/R,2),4);
}
void observe(const vector<Z>&u,int n,int label,double center=-1){
 double S=0,M=0,W=0,best=0;int b=L;
 for(int i=0;i<N;i++){
   double x=(i-L)*dt,v=norm(u[i]);S+=v;M+=v*x;W+=v*x*x;
   if(v>best)best=v,b=i;
 }
 double mid=L+M/S/dt;
 double t=b+.5*(norm(u[b-1])-norm(u[b+1]))/(norm(u[b-1])+norm(u[b+1])-2*best);
 auto val=[&](double x){
   int j=int(x); Z z=0;
   for(int a=-1;a<=2;a++){
     double w=1;for(int m=-1;m<=2;m++)if(m!=a)w*=(x-j-m)/(a-m);
     z+=w*u[j+a];
   }return z;
 };
 cout<<n*dt<<" "<<label<<" "<<M/S<<" "<<(t-L)*dt<<" "<<sqrt(W/S-M*M/S/S)<<" "<<arg(val(mid))<<" "<<arg(val(t))<<" "<<abs(val(mid))<<" "<<sqrt(best)<<" "<<peak<<" "<<neutral<<" "<<(norm(u[20])+norm(u[N-21]))/best<<" "<<arg(val(center<0?mid:center))<<" "<<abs(val(center<0?mid:center))<<" "<<((center<0?mid:center)-L)*dt<<"\n";
}
void tangent(Pilot &a,int shape,int n){
 vector<Z>u(N),p(N);
 for(int i=0;i<N;i++){
    double x=(i-L)*dt;u[i]=polar(amp*env(x,shape),a.wave*x);p[i]=a.quad*u[i];
 }
 for(int j=0;j<=48*5*D;j++){
   if(j%D==0)observe(u,j,n);
   if(j==48*5*D)break;
   double f=g[j%4],step=dt*f*f*(j?1:.5),dr=dt/(f*g[(j+1)%4]);
   for(int i=5;i<N-5;i++)p[i]-=step*(K*((2+a.lambda)*u[i]-u[i+1]-u[i-1])+(h/e/e)*(2.*u[i]-u[i+5]-u[i-5]));
   for(int i=5;i<N-5;i++)u[i]+=dr*p[i];
 }
}
void full(Pilot &a,Pilot &b,int shape,double gam){
 vector<Row>u(N),p(N),v(N),F(N);
 vector<Mean>av(N),bs(N),bp(N),src(N);
 vector<Z>ua(N),ub(N);
 int links[25][4];
 Z rot[2][5];for(int m=0;m<2;m++)for(int z=0;z<5;z++)rot[m][z]=polar(.2,-tau*(m+1)*z/5.);
 using Pair=array<double,2>;
 using Field=array<Z,10>;
 vector<Field> U(N);
 Pair integrated{},half{},q0{},err{};
 double maxerr=0;
 for(int i=0;i<25;i++){
   int x=i/5,z=i%5;
   links[i][0]=(i+5)%25;links[i][1]=(i+20)%25;
   links[i][2]=5*x+(z+x)%5;links[i][3]=5*x+(z+5-x)%5;
 }
 for(int i=0;i<N;i++){
   double x=(i-L)*dt;
   Z z=polar(amp*env(x,shape),a.wave*x),w=polar(amp*env(x,shape),b.wave*x);
   for(int l=0;l<25;l++){
     u[i][l]=real(z*a.psi[l]+w*b.psi[l]);
     p[i][l]=real(z*a.quad*a.psi[l]+w*b.quad*b.psi[l]);
   }
 }
 auto lap=[&](const vector<Mean>&f,int i,int x){
   double z=f[i][x];
   return k*(4*z-f[i+1][x]-f[i-1][x]-f[i][(x+1)%5]-f[i][(x+4)%5])+h*(2*z-f[i-5][x]-f[i+5][x]);
 };
 for(int j=0;j<=48*5*D;j++){
   double gn=g[j%4];
   for(int i=0;i<N;i++)for(int x=0;x<5;x++){
     double z=0;for(int l=x*5;l<x*5+5;l++){z+=u[i][l];peak=max(peak,abs(e*gn*u[i][l]));}
     av[i][x]=.2*z;neutral=max(neutral,abs(.2*z));
   }
   if(peak>=1)abort();
   for(int i=5;i<N-5;i++)for(int x=0;x<5;x++){
     double d=lap(av,i,x)/C,y=gn*(av[i][x]-d),t=1/sqrt(1+y*y);
     bs[i][x]=y*t;bp[i][x]=gn*t*t*t;
     for(int l=x*5;l<x*5+5;l++)v[i][l]=u[i][l]-d;
   }
   for(int i=9;i<N-9;i++)for(int x=0;x<5;x++){
     double mean=0,s=bs[i][x];
     for(int l=x*5;l<x*5+5;l++){
       double z=v[i][l],m=0,f=0;
       for(int t:links[l]){double d=z-v[i][t];m+=d*d;f+=d*(s+bs[i][t/5]);}
       for(int t:{-1,1}){
         double d=z-v[i+t][l],d4=z-v[i+4*t][l];
         m+=.8*d*d+.2*d4*d4;f+=.8*d*(s+bs[i+t][x])+.2*d4*(s+bs[i+4*t][x]);
       }
       F[i][l]=k*f;mean+=k*(f+.5*bp[i][x]*m);
     }
     double y=gn*(.2*(u[i][x*5]+u[i][x*5+1]+u[i][x*5+2]+u[i][x*5+3]+u[i][x*5+4])-lap(av,i,x)/C);
     src[i][x]=.2*gam*mean-e*e*e*e*y*y*y*y*y/gn;
   }
   double step=dt*gn*gn*(j?1:.5)/(e*e),dr=dt/(gn*g[(j+1)%4]);
   for(int i=14;i<N-14;i++)for(int x=0;x<5;x++){
     double m=0;for(int l=x*5;l<x*5+5;l++)m+=F[i][l];
     double add=src[i][x]-lap(src,i,x)/C-.2*gam*m;
     for(int l=x*5;l<x*5+5;l++){
       double z=u[i][l],s=6*z-u[i-1][l]-u[i+1][l];
       for(int t:links[l])s-=u[i][t];
       p[i][l]+=step*(-k*s-h*(2*z-u[i-5][l]-u[i+5][l])+gam*F[i][l]+add);
     }
   }

   // Fourier state from positions before drift, and post-kick half-step momentum.
   // Each independent rotation is applied to every transverse x.
   for(int i=0;i<N;i++)for(int x=0;x<5;x++)for(int m=0;m<2;m++){
      Z f=0; for(int z=0;z<5;z++)f+=rot[m][z]*u[i][5*x+z];
      U[i][2*x+m]=f;
   }
   Pair flux{};
   for(int i=14;i<N-14;i++)for(int x=0;x<5;x++){
     double z=bs[i][x],k1=k*(1-.8*gam*(z+bs[i+1][x])),k4=-.2*k*gam*(z+bs[i+4][x]);
     for(int m=0;m<2;m++){
       int l=2*x+m;
       flux[m]+=imag(conj(U[i][l])*(k1*U[i+1][l]+4*k4*U[i+4][l]+5*h*U[i+5][l]));
     }
   }
   for(int m=0;m<2;m++){half[m]=dt*step*flux[m]; integrated[m]+=half[m];}
   if(j%D==0){
     for(int i=0;i<N;i++){
       Z z=0,w=0;
       for(int l=0;l<25;l++){z+=u[i][l]*conj(a.psi[l]);w+=u[i][l]*conj(b.psi[l]);}
       ua[i]=2.*z/a.norm2;ub[i]=2.*w/b.norm2;
     }
     double tot=0,cen=0;
     for(int t=0;t<N;t++){double y=norm(ua[t])+norm(ub[t]);tot+=y;cen+=y*t;}

     Pair Q{},X{},M{};
     for(int i=0;i<N;i++){
       Pair local{};
       for(int x=0;x<5;x++)for(int m=0;m<2;m++){
         Z f=0;for(int z=0;z<5;z++)f+=rot[m][z]*p[i][5*x+z];
         local[m]-=imag(conj(U[i][2*x+m])*f);
       }
       for(int m=0;m<2;m++){Q[m]+=local[m];X[m]+=local[m]*(i-L)*dt;M[m]+=max(0.,-local[m]);}
     }
     for(int m=0;m<2;m++){
       if(!j)q0[m]=X[m]-integrated[m];
       err[m]=(X[m]-integrated[m]-q0[m])/Q[m];
       // Integer-time moment from centered momentum. First input has just a half kick.
       X[m]-=half[m]*(j?.5:1.);
     }
     double xm=(X[0]+X[1])/(Q[0]+Q[1]);
     cout<<(cen/tot-L)*dt<<" "<<xm;
     for(int m=0;m<2;m++)cout<<" "<<Q[m]<<" "<<X[m]/Q[m]<<" "<<M[m]/Q[m]<<" "<<err[m];
     cout<<"\n";
     observe(ua,j,1,L+xm/dt);observe(ub,j,2,L+xm/dt);
   }
   if(j==48*5*D)break;
   for(int i=14;i<N-14;i++)for(int l=0;l<25;l++)u[i][l]+=dr*p[i][l];
 }
}
int main(int argc,char**argv){
 D=atoi(argv[1]);e=1./D;dt=.2*e;k=K*e*e;h=1+K-k;L=5*D*atoi(argv[2]);N=2*L+1;
 R=atof(argv[3]);int shape=atoi(argv[4]);amp=atof(argv[5]);double gam=atof(argv[6]);
 cout<<setprecision(15);
 double p1=atof(argv[7]),p2=atof(argv[8]);Pilot a(1,p1),b(2,p2);
 if(gam>=0)full(a,b,shape,gam);
 else {if(p1<2)tangent(a,shape,1);if(p2<2)tangent(b,shape,2);}
}
