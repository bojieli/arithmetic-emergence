#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
constexpr double c=.712768189823743;
struct Field {
 int n,N;
 vector<double>u,p,F;
 Field(int n,int C):n(n),N(n*C),u(N),p(N),F(N){}
 void spatial(int C,double h){
    for(int i=0;i<N;i++){
        int j=i+C<N?i+C:i+C-N,k=i-C>=0?i-C:i-C+N;
        F[i]=c*c/(12*h*h)*(16*(u[j]+u[k])-30*u[i]-u[j+C<N?j+C:j+C-N]-u[k-C>=0?k-C:k-C+N]);
    }
 }
 void step(double dt,int it){
    if(!it)for(int i=0;i<N;i++)p[i]=u[i]+dt*p[i]+.5*dt*dt*F[i];
    else for(int i=0;i<N;i++)p[i]=2*u[i]-p[i]+dt*dt*F[i];
    u.swap(p);
 }
};
int main(int argc,char **argv){
 int k=atoi(argv[1]),moving=atoi(argv[2]),model=atoi(argv[3]);
 double A=atof(argv[4]),h=atof(argv[5]),dt=atof(argv[6]);
 double m=k==1?.3594356706798569:.4156269377774533;
 int n=lround(160/h),stride=lround(1.024/dt),C=model<2?25:5;
 if(n%250||fabs(stride*dt-1.024)>1.e-10)return 1;
 Field f(n,C);
 int idx[25][4];double re[25],im[25];
 double w[5]={1,k==1?.4832239945716855:.30901699437494745,k==1?.13480999417820874:.30901699437494745,0,0};
 w[3]=w[2];w[4]=w[1];
 double norm=sqrt((1+2*w[1]*w[1]+2*w[2]*w[2])/5);
 for(int i=0;i<25;i++){
   int x=i/5,z=i%5;
   re[i]=w[x]/norm*cos(2*M_PI*k*z/5);im[i]=w[x]/norm*sin(2*M_PI*k*z/5);
   idx[i][0]=5*((x+1)%5)+z;idx[i][1]=5*((x+4)%5)+z;
   idx[i][2]=5*x+(z+x)%5;idx[i][3]=5*x+(z+5-x)%5;
 }
 for(int j=0;j<n;j++){
   double x=h*j-80, a=A*exp(-.5*pow(x*m/5.5,2)),phase=-moving*1.6*m*x;
   double r=a*cos(phase),b=a*sin(phase);
   if(C==25) for(int i=0;i<25;i++){f.u[25*j+i]=r*re[i]-b*im[i];f.p[25*j+i]=-.55*(b*re[i]+r*im[i]);}
   else {f.u[5*j]=r;f.u[5*j+1]=b;f.p[5*j]=-.55*b;f.p[5*j+1]=.55*r;}
 }
 for(int t=0;t<=80*stride;t++){
    if(t%stride==0)for(int j=0;j<n;j+=n/250){
      double z[3]={};
      if(C==25)for(int i=0;i<25;i++){double a=f.u[25*j+i];z[0]+=.08*a*re[i];z[1]-=.08*a*im[i];z[2]+=.04*a;}
      else {z[0]=f.u[5*j]+f.u[5*j+3];z[1]=f.u[5*j+1]+f.u[5*j+4];z[2]=f.u[5*j+2];}
      fwrite(z,8,3,stdout);
    }
    f.spatial(C,h);
    if(C==25)for(int j=0;j<n;j++){
       double b[25],sum=0;
       auto u=&f.u[25*j],F=&f.F[25*j];
       for(int i=0;i<25;i++)b[i]=u[i]*(2+u[i]);
       for(int i=0;i<25;i++){
          auto v=idx[i];
          F[i]-=(1+u[i])*(4*b[i]-b[v[0]]-b[v[1]]-b[v[2]]-b[v[3]])/16;
          sum+=F[i];
       }
       if(model==1)for(int i=0;i<25;i++)F[i]-=sum/25;
    }
    else for(int j=0;j<n;j++){
       auto u=&f.u[5*j],F=&f.F[5*j];
       double s=1+(model==2?u[2]:0);
       F[2]-=.5*s*m*m*(u[0]*u[0]+u[1]*u[1]);
       for(int i=0;i<2;i++){
          F[i]-=m*m*s*s*u[i];
          if(model==3)F[i+3]-=m*m*(u[i+3]+2*u[2]*u[i]);
       }
    }
    f.step(dt,t);
 }
}
