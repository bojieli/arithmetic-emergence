#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <cassert>
#include <vector>
using namespace std;
constexpr int N=10,S=N*N*N,V=5*S;
using Field=array<double,V>;
using Record=array<Field,6>;
using Site=array<double,S>;
struct Links {int a[3][6];};
Links topology[V];
constexpr double K0=.20890894205034952,Gamma=.032,C=12*(1+K0);
double K,H,rho,kappa,d,diag[6];
int point(int x,int y,int w,int z){
 return (z+100)%5+5*((x+N)%N+N*((y+N)%N+N*((w+N)%N)));
}
void setup(int D){
 d=D;K=K0/(d*d);H=1+K0-K;rho=.04*H;kappa=.04*K;
 for(int t=0;t<6;t++)diag[t]=2+.04*(-.8+.2*log(t%4==1||t%4==2?35.209983648649875:84.79318771573914)-6*(1+K0));
 for(int i=0;i<V;i++){
  int z=i%5,x=i/5%N,y=i/(5*N)%N,w=i/(5*N*N);
  for(int a=0;a<3;a++)for(int k=0;k<6;k++){
   int j=(a==0?1:a==1?4:5)*(k%2?-1:1);
   topology[i].a[a][k]=point(x+(k<2?j:0),y+(k/2==1?j:0),w+(k>=4?j:0),z+(k/2==1?x*j:0));
  }
 }
}
double linear(const Field&q,int i,int t){
 double x=diag[t]*q[i];
 for(int l:topology[i].a[0])x+=kappa*q[l];
 for(int l:topology[i].a[2])x+=rho*q[l];
 return x;
}
void filter(const Site&q,Site&r){
 for(int i=0;i<S;i++){
  double x=0.;
  for(int l:topology[5*i].a[0])x+=K*q[l/5];
  for(int l:topology[5*i].a[2])x+=H*q[l/5];
  r[i]=.5*q[i]+x/C;
 }
}
void force(const Field&q,Field&F,bool nonlinear){
 if(!nonlinear){F.fill(0.);return;}
 Site n,s,b,U,Z;Field c;
 for(int i=0;i<S;i++){
  double t=0.;for(int z=0;z<5;z++)t+=q[5*i+z];
  n[i]=t/5;
  for(int z=0;z<5;z++)c[5*i+z]=q[5*i+z]-n[i];
 }
 filter(n,s);
 for(int i=0;i<S;i++)b[i]=s[i]/sqrt(1+s[i]*s[i]);
 for(int i=0;i<S;i++){
  double x=0,E=0,inv=1./sqrt(1+s[i]*s[i]);
  for(int a:{0,2})for(int l:topology[5*i].a[a]){
   int j=l/5;double r=s[i]-s[j],w=a?H:K;
   x+=w*(b[i]+b[j])*r;E+=.5*w*r*r;
  }
  for(int z=0;z<5;z++){
   int k=5*i+z;double y=0;
   for(int a:{0,1})for(int l:topology[k].a[a]){
    double w=K*(a?.2:.8),r=c[k]-c[l];
    y+=w*(b[i]+b[l/5])*r;E+=.1*w*r*r;
   }
   F[k]=.04*Gamma*y;
  }
  U[i]=.04*(Gamma*(x+E*inv*inv*inv)-s[i]*s[i]*s[i]*s[i]*s[i]/(d*d*d*d));
 }
 filter(U,Z);
 for(int i=0;i<V;i++)F[i]+=Z[i/5];
}
double clip(double a,double R){assert(isfinite(a));return min(R,max(-R,a));}
void expand(Record&x,Record&f,bool nonlinear,double R){
 for(int t:{2,1,3,4}){
  force(x[t],f[t],nonlinear);
  int j=t<=2?-1:1;
  for(int i=0;i<V;i++)x[t+j][i]=clip(linear(x[t],i,t)+f[t][i]-x[t-j][i],R);
 }
}
struct Pair {int target,row;};
vector<Pair> stage[2];
void rows(int mask){
 for(auto&p:stage)p.clear();
 auto visible=[&](int i){return (mask>>(i%5))&1;};
 for(int i=0;i<V;i++)if(!visible(i)){
  if(i/5%5==0){stage[1].push_back({i,topology[i].a[0][0]});continue;}
  bool found=false;
  for(int k:{2,3}){
   int j=topology[i].a[0][k],other=topology[j].a[0][k];
   if(visible(j)&&visible(other)){stage[0].push_back({i,j});found=true;break;}
  }
  assert(found);
 }
}
void invert(Record&obs,Record&x,Record&f,double R,bool nonlinear){
 for(Field&q:x)q.fill(0.);
 for(int iter=0;iter<(nonlinear?24:1);iter++){
  expand(x,f,nonlinear,R);
  for(int pass=0;pass<2;pass++){
   for(int t=1+pass;t<=4-pass;t++){
    for(auto b:stage[pass]){
     int j=b.row;
     obs[t][b.target]=0.;
     double y=obs[t-1][j]+obs[t+1][j]-linear(obs[t],j,t)-f[t][j];
     obs[t][b.target]=y/kappa;
    }
   }
  }
  for(int t:{2,3})for(int i=0;i<V;i++)x[t][i]=clip(obs[t][i],R);
 }
}
static Record truth,obs,x,f;
void trials(int D,int level,bool nonlinear,double noise,int mask){
 double R=level==0?5.e-6/pow(d,4):(level==1?.02:.2);
 double A=level==0?.1*R:level==1?.001:.02;
 mt19937_64 rng(288+100*D+level);
 auto draw=[&](){return 2.*(rng()>>11)*0x1p-53-1.;};
 for(int t:{2,3})for(double&u:truth[t])u=A*draw();
 expand(truth,f,nonlinear,100.);
 rows(mask);
 double peak=0.;
 for(int t=0;t<6;t++)for(int i=0;i<V;i++){
  peak=max(peak,abs(truth[t][i]));
  obs[t][i]=(mask>>(i%5))&1?truth[t][i]+noise*A*draw():0.;
 }
 assert(peak<=R);
 invert(obs,x,f,R,nonlinear);
 double err=0,rms=0;
 for(int t:{2,3})for(int i=0;i<V;i++){
  double e=(x[t][i]-truth[t][i])/A;
  err=max(err,abs(e));rms+=e*e;
 }
 printf("recover %d %d %d %.10g %d %.16g %.16g %.16g\n",D,level,int(nonlinear),noise,mask,peak/R,err,sqrt(rms/(2*V)));
}
void witness(int separation,double A,bool nonlinear){
 int a[5][5]={{0,0,0,-1,0},{0,0,0,-1,0},{0,0,-1,1,-1},{0,0,-1,1,-1},{0,0,0,-1,0}};
 int b[5][5]={{0,-1,0,1,1},{0,-1,0,1,1},{0,1,0,0,0},{0,1,0,0,0},{0,-1,0,1,1}};
 for(int i=0;i<V;i++){
  int X=i/5%5,Y=i/(5*N)%N,z=i%5;
  int h=(separation==1?a[X][z]:b[X][z])*(Y%2?-1:1);
  truth[2][i]=truth[3][i]=A*h;
  x[2][i]=x[3][i]=-A*h;
 }
 expand(truth,f,nonlinear,1.);expand(x,f,nonlinear,1.);
 double err=0;
 for(int t=0;t<6;t++)for(int i=0;i<V;i++)if(i%5==0||i%5==separation)err=max(err,abs(truth[t][i]-x[t][i]));
 printf("pair %d %d %.12g %.16g\n",separation,int(nonlinear),A,err);
}
int main(){
 setup(1);
 for(int sep:{1,2})for(double A:{.01,.005,.0025,.00125})for(bool nl:{false,true})witness(sep,A,nl);
 for(int D:{1,2,4}){
  setup(D);
  for(int level:{0,1,2})if(level!=2||D==1)for(bool nl:{false,true})if(level==0||nl)for(double noise:{0.,1.e-10,1.e-8})
  for(int mask=0;mask<32;mask++)if(__builtin_popcount(mask)==3)trials(D,level,nl,noise,mask);
 }
}
