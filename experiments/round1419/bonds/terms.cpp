#include <random>
#define __device__
#define __constant__
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include "graph.h"
using namespace std;
 __device__ double bond(double B,int i,int j,int b){
 double contrast=b==0?0.:b==1?.05:b==2?.15:b==3?.30:.50;
 return B/(1.+(((i+j/5)&1)?contrast:-contrast));
}
int main(int argc,char**argv){
 double s=atof(argv[1]),h=atof(argv[2]),dt=atof(argv[3]),W=20,A=.0512;
 double B=.95,scale=1,radius=24*s;
 int ell=atoi(argv[4]),full=atoi(argv[5]),T=4800,n=ceil((sqrt(2*B)*T+86*s*scale)/h),L=125*(n+1);
 vector<double>x(5*L),p(5*L);
 mt19937_64 rng(atoi(argv[6]));normal_distribution<double> normal;
 double dis[4][125],vel[4][125];
 for(int c=0;c<4;c++)for(int j=0;j<125;j++){dis[c][j]=normal(rng);vel[c][j]=.4*normal(rng);}
 for(int c=0;c<4;c++)for(int j=0;j<25;j++){
  double a=0,b=0;
  for(int y=0;y<5;y++){a+=dis[c][25*y+j];b+=vel[c][25*y+j];}
  for(int y=0;y<5;y++){dis[c][25*y+j]-=a/5;vel[c][25*y+j]-=b/5;}
 }
 double modes[8][4][125];
 FILE *mfile=fopen("carriers.txt","r");
 if(!mfile)return 7;
 for(auto &pair:modes)for(auto &q:pair)for(double &val:q)if(fscanf(mfile,"%lf",&val)!=1)return 7;
 fclose(mfile);
 double u0,u1,tail;
 FILE* params=fopen("params.txt","r");
 if(!params||fscanf(params,"%lf%lf%lf",&u0,&u1,&tail)!=3)return 4;
 fclose(params);
 double f0=sqrt(m0*m0-(m0*m0-u0*u0)/(s*s)),f1=sqrt(m1*m1-(m1*m1-u1*u1)/(s*s));
 vector<double> tab(8193*3);
 FILE* file=fopen("profile.txt","r");
 if(!file)return 4;
 for(int k=0;k<=8192;k++){
  double t;
  if(fscanf(file,"%lf%lf%lf%lf",&t,&tab[k*3],&tab[k*3+1],&tab[k*3+2])!=4||t!=k*.125)return 4;
 }
 fclose(file);
 for(int i=1;i<=n;i++){
  double r=i*h,G=r*A*exp(-.5*r*r/(W*W*scale*scale)),y=r/(s*scale);
  auto interp=[&](int j){
   if(y>1024)return j==0?tail/y:0.;
   int k=clamp(int(8*y)-1,0,8189);
   double result=0;
   for(int b=0;b<4;b++){
    double v=tab[(k+b)*3+j];
    for(int c=0;c<4;c++)if(c!=b)v*=(8*y-k-c)/(b-c);
    result+=v;
   }
   return result;
  };
  double U=interp(0)/(s*s),A0=interp(1)/(s*s),A1=interp(2)/(s*s);
  for(int j=0;j<125;j++){
   int z=i*125+j;
   x[z]=r*(-U+A0*modes[ell][0][j]+A1*modes[ell][2][j]);p[z]=r*(A0*f0*modes[ell][1][j]+A1*f1*modes[ell][3][j]);
   if(!ell){
    double phi=-.5*(m0*m0+m1*m1)*A*A*sqrt(M_PI)*W*W*W*erf(r/W)/(4*B*r);
    x[z]=r*phi+G*(modes[ell][0][j]+modes[ell][2][j]);p[z]=G*(m0*modes[ell][1][j]+m1*modes[ell][3][j]);
   }
   double eps=.006;
   x[z]+=eps*G*dis[0][j];p[z]+=eps*G*vel[0][j];
   for(int c=0;c<4;c++){
    eps=0;
    x[z+(c+1)*L]=x[z]+eps*G*dis[0][j];
    p[z+(c+1)*L]=p[z]+eps*G*vel[0][j];
   }
  }
 }
 // u=r(X-1). Use only the untouched homogeneous launch as the source.
 if(atoi(argv[7]))for(int c=1;c<5;c++)for(int i=1;i<n;i++)for(int j=0;j<125;j++){
  int k=i*125+j;
  double alpha=B/bond(B,i,j,c)-1.;
  for(auto field:{x.data(),p.data()}){
   double hi=field[k+125]/(i+1.);
   double lo=i==1?(4*field[k]-hi)/3.:field[k-125]/(i-1.);
   field[k+c*L]=field[k]-.25*i*alpha*(hi-lo);
  }
 }
for(int b=0;b<5;b++){int offset=b*L,end=n;double kin=0,grad=0,graph=0,meanK=0,meanG=0;
    double E=0,Q=0,I=0,C=0,proj[8]={};
    for(int i=1;i<end;i++){
     double r=i*h,z[125],P=0,D=0,weight=0,K=0,J=0,U=0;
     double mean=0;
     for(int j=0;j<125;j++)mean+=x[offset+125*i+j]/125;
     for(int j=0;j<125;j++){
      int k=offset+125*i+j;
      double y=x[k]-mean;z[j]=y*(2*(1+mean/r)+y/r);
      double slope=(x[k+125]*i-x[k]*(i+1))/sqrt(i*(i+1.))/h;
      P+=p[k];double coeff=bond(B,i,j,b);
      D+=coeff*slope;weight+=coeff;K+=.5*p[k]*p[k];J+=.5*coeff*slope*slope;
      if(i==1){
       double w[]={modes[ell][0][j],modes[ell][1][j],modes[ell][2][j],modes[ell][3][j]};
       for(int m=0;m<4;m++){
        proj[m]+=x[k]*w[m]/(125*h);
        proj[4+m]+=p[k]*w[m]/(125*h);
       }
      }
     }
     for(int j=0;j<125;j++){
      int X=j/5%5,Y=j/25,Z=j%5;
      double dx=z[25*Y+5*((X+1)%5)+Z]-z[j],dy=z[25*((Y+1)%5)+5*X+(Z+X)%5]-z[j];
      U+=(dx*dx+dy*dy)/64;
     }
     double H=K+U-P*P/250,G=J-.5*D*D/weight;

 kin+=K;grad+=J;graph+=U;meanK+=K+U-H;meanG+=J-G;
 }
 printf("%s %s %s %d",argv[2],argv[6],argv[7],b);
 for(double d:{kin,grad,graph,meanK,meanG})printf(" %.17g",d*h/125);
 puts("");
 }
}
