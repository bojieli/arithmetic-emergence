#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
#include <vector>
#include <string>
using namespace std;
constexpr double c=.712768189823743,v=.5337;
const double g=1/sqrt(1-v*v/(c*c));
constexpr int C=25;
int idx[C][4];
double re[C],im[C],mass;
void init(int k){
 mass=k==1?.3594356706798569:.4156269377774533;
 double w[5]={1,k==1?.4832239945716855:.30901699437494745,k==1?.13480999417820874:.30901699437494745,0,0};
 w[3]=w[2];w[4]=w[1];
 double norm=sqrt((1+2*w[1]*w[1]+2*w[2]*w[2])/5);
 for(int i=0;i<25;i++){
  int x=i/5,z=i%5;
  re[i]=w[x]/norm*cos(2*M_PI*k*z/5);im[i]=w[x]/norm*sin(2*M_PI*k*z/5);
  idx[i][0]=5*((x+1)%5)+z;idx[i][1]=5*((x+4)%5)+z;
  idx[i][2]=5*x+(z+x)%5;idx[i][3]=5*x+(z+5-x)%5;
 }
}
void step(const double*__restrict u,double*__restrict old,double h,double dt,int n,bool first){
 double a=c*c*dt*dt/(12*h*h)*(first?.5:1.),b=dt*dt*(first?.5:1.)/16.;
 for(int j=0;j<n;j++){
  auto x=u+j*C;
  auto o=old+j*C;
  double f[C];
  for(int i=0;i<C;i++)f[i]=x[i]*(2+x[i]);
  for(int i=0;i<C;i++){
   auto h=idx[i];double G=4*f[i]-f[h[0]]-f[h[1]]-f[h[2]]-f[h[3]];
   double d=a*(16*(x[i-C]+x[i+C])-30*x[i]-x[i-2*C]-x[i+2*C])-b*(1+x[i])*G;
   o[i]=first?x[i]+dt*o[i]+d:2*x[i]-o[i]+d;
  }
 }
}
void extend(double*u,int n,bool mirror){
 for(int j=1;j<=2;j++)for(int i=0;i<C;i++){
  u[i-j*C]=u[i+(mirror?j:n-j)*C];
  u[i+(n-1+j)*C]=u[i+(mirror?n-1-j:j-1)*C];
 }
}
void basis(int n,double x,double*w,double*dw){
 for(int i=0;i<n;i++){
  double a=1,b=0;
  for(int j=0;j<n;j++)if(i!=j){b=(b*(x-j)+a)/(i-j);a*=(x-j)/(i-j);}
  w[i]=a;dw[i]=b;
 }
}
void save(const char*name,vector<double>&z,int N){
 FILE*f=fopen(name,"wb");
 for(int i=0;i<2*N;i++)for(int x=0;x<5;x++)for(int y=0;y<5;y++)
  fwrite(&z[i*C+x*5],8,5,f);
 fclose(f);
}
#ifndef EVOLVE
int main(int argc,char**argv){
 int k=atoi(argv[1]);double h=atof(argv[2]),dt=atof(argv[3]);string prefix=argv[4];
 double peak=.03;
 init(k);
 int N=lround(320/h),n=lround(448/h)+1;
 vector<double>r(2*N*C),b(r.size()),A((n+4)*C),B(A.size());
 auto initial=[&](int j,double*x,double*p){
  double e=peak*exp(-.5*pow(j*h*mass/5.5,2));
  for(int i=0;i<C;i++){x[i]=e*re[i];p[i]=-.55*e*im[i];}
 };
 for(int j=0;j<N;j++)initial(j-N/2,&r[j*C],&r[(N+j)*C]);
 save((prefix+"_rest.bin").c_str(),r,N);
 double *x=A.data()+2*C,*p=B.data()+2*C;
 for(int j=0;j<n;j++)initial(j,x+j*C,p+j*C);
 for(int i=0;i<C;i++){b[N/2*C+i]=x[i];b[(N+N/2)*C+i]=g*p[i];}
 int next=1;
 double q=g*v*h/(c*c*dt);
 double buffer[6][6][C];
 for(int t=0;next<=N/2;t++){
   int t0=int(floor(next*q))-2,j0=int(floor(g*next))-2;
   if(t>=t0){
     for(int j=0;j<6;j++)copy_n(x+(j0+j)*C,C,buffer[t-t0][j]);
     if(t==t0+5){
       double wx[6],dx[6],wt[6],dw[6];
       basis(6,g*next-j0,wx,dx);basis(6,q*next-t0,wt,dw);
       for(int i=0;i<C;i++){
         double u=0,px=0,pt=0;
         for(int a=0;a<6;a++)for(int j=0;j<6;j++){
          double d=buffer[a][j][i];
          u+=wt[a]*wx[j]*d;px+=wt[a]*dx[j]*d;pt+=dw[a]*wx[j]*d;
         }
         // Stored rest data are at |x'| and |t'|. Negative lab x implies x'<0, t'>0.
         double P=g*(pt/dt+v*px/h);
         int l=N/2-next,s=N/2+next,other=5*(i/5)+(5-i%5)%5;
         b[l*C+i]=u;b[(N+l)*C+i]=P;
         if(s<N){b[s*C+other]=u;b[(N+s)*C+other]=-P;}
       }
       next++;
     }
   }
   extend(x,n,true);step(x,p,h,dt,n,t==0);swap(x,p);
 }
 save((prefix+"_boost.bin").c_str(),b,N);
 fprintf(stderr,"done %s h %.5f dt %.5f ratio %.9f\n",prefix.c_str(),h,dt,1/g);
}
#endif
