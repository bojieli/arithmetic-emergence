#include<bits/stdc++.h>
using namespace std;
constexpr int L=1005;
using row=double[L];
struct Field{row x[5],p[5],a[5],g[5];} U,V;
int N;double h,dt;row ir,damp;
double pre[4][125][1601];
void step(Field&F,bool start){
 for(int c=0;c<5;c++){
  auto x=F.x[c],a=F.a[c],p=F.p[c];
  x[N+1]=x[N];x[N+2]=x[N-1];
  for(int k=1;k<=N;k++){
   a[k]=((k==1?x[1]:-x[k-2])+16*(x[k-1]+x[k+1])-30*x[k]-x[k+2])/(12*h*h)+F.g[c][k];
   if(!start)p[k]=(p[k]+dt*.5*a[k])*damp[k];
  }
 }}
void drift(Field&F){
 for(int c=0;c<5;c++)for(int k=1;k<=N;k++){
  F.p[c][k]=F.p[c][k]*damp[k]+dt*.5*F.a[c][k];F.x[c][k]+=dt*F.p[c][k];}}
int main(int argc,char**argv){
 ifstream f("mixed_swap.bin",ios::binary);f.read((char*)pre,sizeof(pre));assert(f);
 int q=atoi(argv[1]);dt=atof(argv[2]);h=atof(argv[3]);N=round(atof(argv[4])/h);assert(N<L-2);int T=round(atof(argv[5])/dt);
 double mu=.17274575140626314,b=0.3872358709262116;
 double c0=2*(mu+b)/5,c1=2*(mu*cos(4*M_PI/5)+b*cos(2*M_PI/5))/5,c2=2*(mu*cos(8*M_PI/5)+b*cos(4*M_PI/5))/5;
 double a0=c0-c2,a1=c1-c2,d=(1-cos(2*M_PI*q/5))/20;
 row g[5],v[5],s,t;
 for(int i=1;i<=N;i++){
  double r=i*h;int j=round(r*4);
  ir[i]=1/r;damp[i]=exp(-dt*.15*pow(max(0.,(r-N*h*.6)/(.4*N*h)),3));
  double u=0;
  for(int c=0;c<5;c++)u+=pre[0][c][j]/5;
  for(int c=0;c<5;c++){
   U.x[c][i]=r*pre[0][c][j];U.p[c][i]=r*pre[1][c][j];
   V.x[c][i]=r*(pre[0][c][j]-u);V.p[c][i]=U.p[c][i];}}
 cout<<setprecision(16);
 double e=atof(argv[6]);
 for(int k=1;k<=N;k++){
   double mu=0,mp=0;
   for(int c=0;c<5;c++){mu+=U.x[c][k]*.2;mp+=U.p[c][k]*.2;}
   for(int c=0;c<5;c++){
    double fx=0;
    for(int j=0;j<5;j++)fx+=.4*cos(4*M_PI*j/5)*pre[0][j][int(round(k*h*4))]*k*h;
    U.x[c][k]+=e*fx*cos(8*M_PI*c/5);
    U.p[c][k]+=e*fx*.581688*sin(8*M_PI*c/5);}}
 for(int m=0;m<=T;m++){
  double avg0=0,avg1=0,avg2=0;
  for(int a=0;a<5;a++){avg0+=U.x[a][N]/5;avg1+=U.x[a][N-1]/5;avg2+=U.x[a][N-2]/5;}
  double next=avg0-dt*(3*avg0-4*avg1+avg2)/(2*h);
  for(int k=1;k<=N;k++)s[k]=t[k]=0;
  for(int c=0;c<5;c++)for(int k=1;k<=N;k++){
   double y=U.x[c][k]*ir[k];g[c][k]=U.x[c][k]*(1+.5*y);v[c][k]=V.x[c][k]*(1+y);
   s[k]+=g[c][k];t[k]+=v[c][k];}
  for(int c=0;c<5;c++){
   int p=(c+1)%5,l=(c+4)%5;
   for(int k=1;k<=N;k++){
    double z=a0*g[c][k]+a1*(g[l][k]+g[p][k])+c2*s[k];
    double dz=a0*v[c][k]+a1*(v[l][k]+v[p][k])+(c2+d)*t[k];
    double x=1+U.x[c][k]*ir[k];
    U.g[c][k]=-x*z;V.g[c][k]=-x*dz-V.x[c][k]*ir[k]*z;}}
  step(U,m==0);step(V,m==0);
  if(false)for(int c=0;c<5;c++)for(int k=1;k<=N;k++){
    V.x[c][k]=U.p[c][k];V.p[c][k]=U.a[c][k];}
  if(false){m--;argc=5;continue;} 
  if(m%int(round(2/dt))==0){
   double pp=0,vp=0,vv=0;
   for(int c=0;c<5;c++)for(int k=1;k<=round(80/h);k++){
    double p=U.p[c][k],a=U.a[c][k],x=V.x[c][k],u=V.p[c][k];
    pp+=p*p+a*a/.16;vp+=p*x+u*a/.16;vv+=x*x+u*u/.16;}
   double E=0,re=0,im=0,dre=0,dim=0;
   for(int c=0;c<5;c++){
    auto x=U.x[c],p=U.p[c];double co=cos(8*M_PI*c/5),si=sin(8*M_PI*c/5);
    re+=co*x[1];im+=si*x[1];dre+=co*p[1];dim+=si*p[1];
    for(int k=1;k<=round(100/h);k++){
     double grad=((k==1?-x[1]:x[k-2])-x[k+2]+8*(x[k+1]-x[k-1]))/(12*h)-x[k]*ir[k];
     E+=(.5*(grad*grad+p[k]*p[k])+.25*(x[k]+k*h)*(1+x[k]*ir[k])*(a0*g[c][k]+a1*(g[(c+1)%5][k]+g[(c+4)%5][k])+c2*s[k]))*h*4*M_PI/5;}}
   double y[]={re,im,E};fwrite(y,sizeof(y),1,stdout);}
  if(m)for(int k=round(.6*N);k<=N;k++){
   double mean=0;for(int c=0;c<5;c++)mean+=U.p[c][k]/5;
   for(int c=0;c<5;c++)U.p[c][k]+=mean*(1/(damp[k]*damp[k])-1);}
  drift(U);drift(V);
  for(int c=0;c<5;c++){U.x[c][N]=next;U.p[c][N]=0;}
 }
}
