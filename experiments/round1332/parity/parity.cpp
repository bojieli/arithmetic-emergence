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
 FILE *f=fopen("carriers.txt","r");
 Field c[8][4];
 for(auto &pair:c)for(auto &v:pair)for(auto &z:v.u)if(fscanf(f,"%lf",&z)!=1)return 2;
 fclose(f);
 f=fopen("../../round1316/interference/params.txt","r");
 double m0,m1,tail;if(fscanf(f,"%lf%lf%lf",&m0,&m1,&tail)!=3)return 3;fclose(f);
 f=fopen("../../round1316/interference/profile.txt","r");
 vector<Field> a(n+1),p(n+1);
 int adj[4][N];
 for(int j=0;j<N;j++){
  int x=j/5%5,y=j/25,z=j%5;
  adj[0][j]=25*y+5*((x+1)%5)+z;
  adj[1][j]=25*y+5*((x+4)%5)+z;
  adj[2][j]=25*((y+1)%5)+5*x+(z+x)%5;
  adj[3][j]=25*((y+4)%5)+5*x+(z+5-x)%5;
 }
 for(int k=0;k<=8*n;k++){
  double r=k/8.,U=0,A=0,B=0;
  if(k<=8192){if(fscanf(f,"%lf%lf%lf%lf",&r,&U,&A,&B)!=4)return 4;}
  else U=tail/r;
  if(k%8)continue;
  for(int j=0;j<N;j++){
   double *u=&a[k/8].u[j],*v=&p[k/8].u[j];*u=-r*U;
   for(int l=0;l<2;l++){
    double t=l?beta:alpha,xx=c[mode][2*l].u[j],yy=c[mode][2*l+1].u[j],w=r*factor*(l?B:A);
    *u+=w*(cos(t)*xx-sin(t)*yy);
    *v+=w*(l?m1:m0)*(sin(t)*xx+cos(t)*yy);
   }
  }
 }
 fclose(f);
 double cs[2][5],sn[2][5];
 for(int m=0;m<2;m++)for(int j=0;j<5;j++){
  double phase=2*M_PI*(m+1)*j/5;cs[m][j]=cos(phase)/5;sn[m][j]=-sin(phase)/5;
 }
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
   double charge=0;
   for(int r=1;r<n;r++)for(int k=0;k<125;k+=5)for(int m=0;m<2;m++){
    double u=0,w=0,v=0,z=0;
    for(int j=0;j<5;j++){
     double x=a[r].u[k+j],y=p[r].u[k+j];
     u+=cs[m][j]*x;w+=sn[m][j]*x;v+=cs[m][j]*y;z+=sn[m][j]*y;
    }
    charge+=(m+1)*(w*v-u*z);
   }
   double row[]={k*abs(dt),whole?E/N:0,whole?Q/N:0,C/N,H/N,J/N,Jhalf/N,bond/N};
   fwrite(row,sizeof(double),8,stdout);
   double proj[9]={charge/25};
   for(int j=0;j<125;j++)for(int l=0;l<4;l++){
    proj[1+l]+=a[1].u[j]*c[mode][l].u[j]/125;
    proj[5+l]+=p[1].u[j]*c[mode][l].u[j]/125;
   }
   fwrite(proj,sizeof(double),9,stdout);
   if(k%800==0)fflush(stdout);
  }
  if(k==lround(T/abs(dt)))break;
  drift(b*dt/2);kick(b*dt);drift((b+d)*dt/2);kick(d*dt);drift((b+d)*dt/2);kick(b*dt);drift(b*dt/2);
 }
}
