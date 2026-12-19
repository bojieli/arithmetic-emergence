#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
constexpr int N=125;
struct Field { double u[N]; };
int main(int argc,char**argv){
 if(argc!=7)return 1;
 int T=atoi(argv[1]),mode=atoi(argv[3]),n=ceil(.975*T)+125;
 double dt=atof(argv[2]),alpha=atof(argv[4]),beta=atof(argv[5]),factor=atof(argv[6]);
 FILE *f=fopen("../../round1316/interference/carriers.txt","r");
 Field c[8][4];
 for(auto &pair:c)for(auto &v:pair)for(auto &z:v.u)if(fscanf(f,"%lf",&z)!=1)return 2;
 fclose(f);
 double m0=.4156269377774534,m1=.3594356706798569,s=atof(argv[4]);int ell=atoi(argv[5]);alpha=beta=0;
 vector<Field> a(n+1),p(n+1);
 int adj[4][N];
 for(int j=0;j<N;j++){
  int x=j/5%5,y=j/25,z=j%5;
  adj[0][j]=25*y+5*((x+1)%5)+z;
  adj[1][j]=25*y+5*((x+4)%5)+z;
  adj[2][j]=25*((y+1)%5)+5*x+(z+x)%5;
  adj[3][j]=25*((y+4)%5)+5*x+(z+5-x)%5;
 }
 double u0,u1,tail;
 char name[128];snprintf(name,sizeof(name),"../../round1307/partition/params%d.txt",ell);
 FILE* params=fopen(name,"r");
 if(!params||fscanf(params,"%lf%lf%lf",&u0,&u1,&tail)!=3)return 4;
 fclose(params);
 double f0=sqrt(m0*m0-(m0*m0-u0*u0)/(s*s)),f1=sqrt(m1*m1-(m1*m1-u1*u1)/(s*s));
 vector<double> tab(8193*3);
 snprintf(name,sizeof(name),"../../round1307/partition/profile%d.txt",ell);
 FILE* file=fopen(name,"r");
 if(!file)return 4;
 for(int k=0;k<=8192;k++){
  double t;
  if(fscanf(file,"%lf%lf%lf%lf",&t,&tab[k*3],&tab[k*3+1],&tab[k*3+2])!=4||t!=k*.125)return 4;
 }
 fclose(file);
 double norms[2]={},first[2]={};
 for(int i=1;i<=n;i++){
  double r=i;
  auto interp=[&](int j){
   double y=r/s*exp((j==0?0:j==1?-1:1)*factor); if(y>1024)return j==0?tail/y:0.;
   int k=clamp(int(8*y)-1,0,8189);
   double result=0;
   for(int b=0;b<4;b++){
    double v=tab[(k+b)*3+j];
    for(int c=0;c<4;c++)if(c!=b)v*=(8*y-k-c)/(b-c);
    result+=v;
   }
   return result;
  };
  double U=interp(0)/(s*s),A0=interp(1)*exp(-1.5*factor)/(s*s),A1=interp(2)*exp(1.5*factor)/(s*s);
  for(int j=0;j<N;j++){
   double *u=&a[i].u[j],*v=&p[i].u[j];*u=-r*U;
   for(int l=0;l<2;l++){
    double t=l?beta:alpha,xx=c[mode][2*l].u[j],yy=c[mode][2*l+1].u[j],w=r*(l?A1:A0);
    if(j==0){
      norms[l]+=w*w;
      if(i==1)first[l]=w;
      if(i==2)fprintf(stderr,"curvature %d %.16g\n",l,.95*(w/first[l]-2));
    }
    *u+=w*(cos(t)*xx-sin(t)*yy);
    *v+=w*(l?f1:f0)*(sin(t)*xx+cos(t)*yy);
   }
  }
 }
 fprintf(stderr,"norms %.16g %.16g\n",norms[0],norms[1]);
 auto drift=[&](double h){for(int r=1;r<n;r++)for(int j=0;j<N;j++)a[r].u[j]+=h*p[r].u[j];};
 auto kick=[&](double h){
  for(int r=1;r<n;r++){
   double q[N],ir=1./r;
   for(int j=0;j<N;j++){double u=a[r].u[j];q[j]=u*(2+u*ir);}
   for(int j=0;j<N;j++){
    double u=a[r].u[j];
    double g=q[adj[0][j]]+q[adj[1][j]]+q[adj[2][j]]+q[adj[3][j]]-4*q[j];
    p[r].u[j]+=h*(.95*(a[r-1].u[j]+a[r+1].u[j]-2*u)+(1+u*ir)*g/16);
   }
  }
 };
 double b=1/(2-cbrt(2.)),d=1-2*b;
 for(int k=0;k<=lround(T/abs(dt));k++){
  if(k%lround((T==1?.125:.5)/abs(dt))==0){
   bool whole=k==0||k==lround(T/abs(dt));
   double E=0,Q=0,C=0,H=0,J=0,Jhalf=0,bond=0;
   for(int r=1;r<(whole?n:101);r++){
    double P=0,D=0,K=0,G=0,U=0;
    for(int j=0;j<N;j++){
     double v=p[r].u[j],u=a[r].u[j]/r,x=1+u;
     double diff=a[r+1].u[j]/(r+1)-u;
     P+=v;K+=.5*v*v;D+=diff;G+=.5*.95*r*(r+1)*diff*diff;
     for(int l:{0,2}){
      double y=1+a[r].u[adj[l][j]]/r,t=(x*x-y*y)*r;
      U+=t*t/64;
     }
     if(r==100){
      J-=.95*(r+1)*v*diff;
      Jhalf-=.5*.95*((r+1)*v+r*p[r+1].u[j])*diff;
     }
    }
    E+=K+G+U;Q+=K+G+U-(P*P+.95*r*(r+1)*D*D)/(2*N);
    if(r<=100)C+=K+U+(r<100?G:0);
    if(r==100)bond=G;
    if(r<=24)H+=(r==24?.5:1.)*(K+U-P*P/(2*N))+(r<24?G-.95*r*(r+1)*D*D/(2*N):0);
   }
   double row[]={k*abs(dt),whole?E/N:0,whole?Q/N:0,C/N,H/N,J/N,Jhalf/N,bond/N};
   fwrite(row,sizeof(double),8,stdout);
   for(auto i:{&a[1],&p[1],&a[100]})fwrite(i,sizeof(Field),1,stdout);
   if(k%800==0)fflush(stdout);
  }
  if(k==lround(T/abs(dt)))break;
  drift(b*dt/2);kick(b*dt);drift((b+d)*dt/2);kick(d*dt);drift((b+d)*dt/2);kick(b*dt);drift(b*dt/2);
 }
}
