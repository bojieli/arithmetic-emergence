#include <algorithm>
#include <vector>
#include <cstdio>
#include <cmath>
#include <cstdlib>
using namespace std;
constexpr int N=5,S=N*N,V=5*S;
constexpr double K0=.20890894205034952,C=12*(1+K0),gamma0=.032;
using Field=vector<double>;
int links[V][3][6];
int index(int x,int y,int w,int z){return (z+100)%5+5*((x+N)%N+N*((y+N)%N));}
void init(const char*tag){
 for(int i=0;i<V;i++){
  int z=i%5,x=i/5%N,y=i/(5*N)%N,w=i/(5*N*N),r=tag[x%5]-'0';
  for(int a=0;a<3;a++)for(int b=0;b<6;b++){
   int j=(a==0?1:a==1?4:5)*(b%2?-1:1);
   links[i][a][b]=index(x+(b<2?j:0),y+(b/2==1?j:0),w+(b>=4?j:0),z+(b/2==1?r*j:0));
  }
 }
}
void run(const char*tag,int d,double amp,bool nl,int time,double h){
 double K=K0/(d*d),H=1+K0-K;
 Field q(V),p(V),c(V),n(S),s(S),b(S),F(S),T(S);
 auto filter=[&](const Field&u,Field&v){
  for(int i=0;i<S;i++){
   double x=0.;
   for(int l:links[i*5][0])x+=K*u[l/5];
   for(int l:links[i*5][2])x+=H*u[l/5];
   v[i]=.5*u[i]+x/C;
  }
 };
 double spread[5]={.45,.12,.2,.17,.06},zero[5]={.5,-.25,0.,0.,-.25};
 for(int z=0;z<5;z++){
  double w=h==0?spread[z]:h==1?.2:h==4?zero[z]:(1+.8*cos(2*M_PI*(h-1)*z/5))/5;
  q[z]=p[z]=amp*w;
 }
 auto send=[&](){double a[5];for(int j=0;j<5;j++)a[j]=q[j]/amp;if(fwrite(a,8,5,stdout)!=5)exit(1);};
 send();
 for(int t=0;t<5*d*time;t++){
  double gain=-.8+.2*log(t%4==1||t%4==2?35.209983648649875:84.79318771573914);
  for(int i=0;i<S;i++){
   double a=0.;for(int z=0;z<5;z++)a+=q[i*5+z];
   n[i]=a/5;
   for(int z=0;z<5;z++)c[i*5+z]=q[i*5+z]-n[i];
  }
  filter(n,s);
  for(int i=0;i<S;i++)b[i]=s[i]/sqrt(1+s[i]*s[i]);
  for(int i=0;i<S;i++){
   double E=0.,f=0.;
   for(int a:{0,2})for(int l:links[i*5][a]){
    int j=l/5;double r=s[i]-s[j],v=a?H:K;
    f+=v*(b[i]+b[j])*r;E+=.5*v*r*r;
   }
   for(int z=0;z<5;z++){
    int h=i*5+z;double a=0.,L=0.;
    for(int k:{0,1})for(int l:links[h][k]){
     double r=c[h]-c[l],v=K*(k?.2:.8);
     a+=v*(b[i]+b[l/5])*r;E+=.1*v*r*r;
    }
    for(int l:links[h][0])L+=K*(q[h]-q[l]);
    for(int l:links[h][2])L+=H*(q[h]-q[l]);
    p[h]=2*q[h]-p[h]+.04*(gain*q[h]-L+(nl?gamma0:0.)*a);
   }
   F[i]=nl?gamma0*(f+E*pow(1-b[i]*b[i],1.5))-pow(s[i],5)/(d*d*d*d):0.;
  }
  filter(F,T);for(int i=0;i<V;i++)p[i]+=.04*T[i/5];
  q.swap(p);
  if((t+1)%(5*d/8)==0)send();
 }
}
int main(int argc,char**argv){
 int time=atoi(argv[1]);
 for(int j=2;j<argc;j++){
  const char*tag=argv[j];init(tag);
  for(int d:{40})for(double amp:{.02,-.08})for(int h=0;h<5;h++)run(tag,d,amp,true,time,h);
 }
}
