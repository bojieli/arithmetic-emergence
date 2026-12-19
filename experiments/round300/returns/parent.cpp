#include <algorithm>
#include <vector>
#include <cstdio>
#include <cmath>
#include <cstdlib>
using namespace std;
constexpr int N=15,S=N*N*N,V=5*S;
constexpr double K0=.20890894205034952,C=12*(1+K0),gamma0=.032;
using Field=vector<double>;
int links[V][3][6];
int index(int x,int y,int w,int z){return (z+100)%5+5*((x+N)%N+N*((y+N)%N+N*((w+N)%N)));}
void init(const char*tag){
 for(int i=0;i<V;i++){
  int z=i%5,x=i/5%N,y=i/(5*N)%N,w=i/(5*N*N),r=tag[x%5]-'0';
  for(int a=0;a<3;a++)for(int b=0;b<6;b++){
   int j=(a==0?1:a==1?4:5)*(b%2?-1:1);
   links[i][a][b]=index(x+(b<2?j:0),y+(b/2==1?j:0),w+(b>=4?j:0),z+(b/2==1?r*j:0));
  }
 }
}
void run(int d,double amp,vector<double>&out){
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
 q[0]=amp;
 for(int t=0;t<4;t++){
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
    p[h]=2*q[h]-p[h]+.04*(gain*q[h]-L+gamma0*a);
   }
   F[i]=gamma0*(f+E*pow(1-b[i]*b[i],1.5))-pow(s[i],5)/(d*d*d*d);
  }
  filter(F,T);for(int i=0;i<V;i++)p[i]+=.04*T[i/5];
  q.swap(p);
  for(int x:{1,2})for(int y:{1,2})if(x+y==t+1)for(int z=0;z<5;z++)out.push_back(q[index(x,y,0,z)]);
 }
}
int main(){
 for(const char*tag:{"00000","11111","01234","01324"})for(int d:{1,2})for(double amp:{.001,1.e-5,1.e-7}){
  init(tag);Field a,b;run(d,amp,a);run(d,-amp,b);
  int h=0;
  for(int t:{2,3,4})for(int x:{1,2})for(int y:{1,2})if(x+y==t){
   printf("%s %d %.9g %d %d",tag,d,amp,x,y);
   for(int z=0;z<5;z++,h++)printf(" %.17g",(a[h]-b[h])/(2*amp));
   puts("");
  }
 }
}
