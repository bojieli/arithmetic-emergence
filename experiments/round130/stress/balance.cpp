#include <vector>
#include <array>
#include <algorithm>
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <cstdint>
using namespace std;
using Field=vector<double>;
const double h=.2,K0=.20890894205034952;
int mod(int a,int p){return (a%p+p)%p;}
struct Graph{
 int M,q,X,Y,W,N;
 double K,H;
 using link=array<int,12>;
 vector<link> edge;
 Graph(int m,int twist,double e):M(m),q(twist),X(m==5?10:25),Y(X),W(12),N(X*Y*W*M),K(K0*e*e),H(1+K0-K),edge(N){
  for(int i=0;i<N;i++){
   int z=i%M,w=i/M%W,y=i/M/W%Y,x=i/M/W/Y,k=0;
   for(int j:{1,5})for(int t:{j,-j}){
    edge[i][k++]=idx(x+t,y,w,z);
    edge[i][k++]=idx(x,y+t,w,z+q*t*x);
    edge[i][k++]=idx(x,y,w+t,z);
   }
  }
 }
 int idx(int x,int y,int w,int z){return (((mod(x,X)*Y+mod(y,Y))*W+mod(w,W))*M+mod(z,M));}
 Field lap(const Field&a){
  Field b(N);
  for(int i=0;i<N;i++)for(int j=0;j<12;j++)b[i]+=(j<6?K:H)*(a[i]-a[edge[i][j]]);
  return b;
 }
 Field op(const Field&u,int t){
  Field b(N);
  for(int i=0;i<N;i++){
   int z=i%M,w=i/M%W,y=i/M/W%Y,x=i/M/W/Y;
   int d=t%3;
   if(t<3)b[i]=-.5*(u[edge[i][d]]-u[edge[i][d+3]]);
   else if(t<6)b[i]=-.5*(u[edge[i][d+6]]-u[edge[i][d+9]]);
   else if(t<9)b[i]=-.5*(K*(u[edge[i][d]]-u[edge[i][d+3]])+5*H*(u[edge[i][d+6]]-u[edge[i][d+9]]));
   else if(t==9)b[i]=-.5*(u[idx(x+1,y,w,z+q*y)]-u[idx(x-1,y,w,z-q*y)]);
   else if(t==10)b[i]=-.5*(u[idx(x,y+1,w,z)]-u[idx(x,y-1,w,z)]);
   else b[i]=-.5*(u[idx(x,y,w,z+1)]-u[idx(x,y,w,z-1)]);
  }
  return b;
 }
 Field advance(const Field&a,const Field&b,const Field&J){
  auto z=lap(b);
  for(int i=0;i<N;i++)z[i]=2*b[i]-a[i]+h*h*(J[i]-z[i]);
  return z;
 }
 Field dt(const Field&a,const Field&b){
  Field v(N);
  for(int i=0;i<N;i++)v[i]=(b[i]-a[i])/(2*h);
  return v;
 }
 void study(int kind,int force){
  uint32_t rng=614549;
  auto noise=[&](){rng=rng*1664525u+1013904223u;return rng/4294967296.-.5;};
  Field a(N),b(N),j0(N),j1(N),j2(N);
  for(int i=0;i<N;i++){
   double c=kind==0?1:cos(2*acos(-1.)*kind*(i%M)/M);
   if(i%M==0){
    a[i]=noise();b[i]=noise();j0[i]=force*noise();j1[i]=force*noise();j2[i]=force*noise();
   }else{
    a[i]=c*a[i-i%M];b[i]=c*b[i-i%M];
    j0[i]=c*j0[i-i%M];j1[i]=c*j1[i-i%M];j2[i]=c*j2[i-i%M];
   }
  }
  Field c=advance(a,b,j1),p=advance(b,a,j0),d=advance(b,c,j2);
  Field L=lap(b),L1=lap(c),V=dt(a,c);
  for(int opid=-1;opid<12;opid++){
   bool time=opid<0;
   Field l=time?dt(p,b):op(a,opid),u=time?V:op(b,opid),v=time?dt(b,d):op(c,opid);
   Field S=time?dt(j0,j2):op(j1,opid);
   Field DL=time?dt(lap(a),L1):op(L,opid),LD=lap(u);
   double residual=0,naive=0,comm=0,edgeerr=0;
   long double work=0,torque=0,drift=0,energy=0,raw=0,flux=0;
   for(int i=0;i<N;i++){
    double P=(u[i]*c[i]-b[i]*v[i])/(2*h);
    double Q=(l[i]*b[i]-a[i]*u[i])/(2*h);
    double source=.5*(u[i]*j1[i]-b[i]*S[i]);
    double twist=.5*b[i]*(DL[i]-LD[i]);
    double current=0;
    for(int j=0;j<12;j++){
     const int t=edge[i][j];
     double f=-.5*(j<6?K:H)*(u[i]*b[t]-b[i]*u[t]);
     current+=f;
     if(j%6==0&&time)flux+=(j<6?1:5)*f;
    }
    double x=(P-Q)/h+current-source;
    residual=max(residual,abs(x-twist));naive=max(naive,abs(x));
    comm=max(comm,abs(DL[i]-LD[i]));
    work+=source;torque+=twist;drift+=(P-Q)/h;
    raw+=P;
    energy+=.5*((c[i]-b[i])*(c[i]-b[i])/(h*h)+b[i]*L1[i]);
   }
   if(time){
    auto vel=op(b,6);
    for(int i=0;i<N;i++)flux-=V[i]*vel[i];
   }
   if(residual>1e-10||abs(drift-work-torque)/N>1e-10)exit(2);
   printf("%d %d %.12g %d %d %d %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g\n",
    M,q,K,kind,force,opid,residual,naive,comm,(double)(work/N),(double)(torque/N),(double)(drift/N),
    time?(double)(abs(energy-raw)/N):0,time?(double)(abs(flux)/N):0);
  }
 }
};
int main(){
 for(double e:{1.,.25}){
  for(int q:{0,1,-1}){Graph G(5,q,e);for(int r:{0,1,2})for(int j:{0,1})G.study(r,j);}
  Graph G(25,1,e);
  for(int r:{1,5})for(int j:{0,1})G.study(r,j);
 }
}
