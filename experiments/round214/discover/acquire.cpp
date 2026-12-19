int twist; constexpr int M=MOD;
#include "tile.inc"
#include <vector>
constexpr int S=4000*M;
using Field=array<double,S>;
struct State {Field u{},p{};};
constexpr double eps=.125,dt=.025,k=K*eps*eps,J=1+K-k;
int no(int x,int y,int w,int z){return (((x+20)%20*20+(y+20)%20)*10+(w+10)%10)*M+(z+100)%M;}
int step(int i,int a,int flip){
 int x=i/(200*M),y=i/(10*M)%20,w=i/M%10,z=i%M;
 if(abs(a)==1)x+=a;
 if(abs(a)==2){y+=a/2;z+=(twist==3?(x*x)%5:twist*x)*(a/2);}
 if(abs(a)==3){w+=a/3;if(w<0||w>=10)x+=10*flip;}
 return no(x,y,w,z);
}
struct Graph {
 int to[S][6][3];
 Graph(int flip){
  for(int i=0;i<S;i++)for(int a=0;a<6;a++){
   int j=i,h=(a%2?-1:1)*(1+a/2);
   for(int t=1;t<=5;t++){
    j=step(j,h,flip);if(t==1||t>=4)to[i][a][t==1?0:t-3]=j;
   }
   auto parity=[](int l){return (l/(200*M)+l/(10*M)%20+l/M%10)%2;};
   if(parity(i)==parity(to[i][a][0])||parity(i)==parity(to[i][a][2]))abort();
   if(step(to[i][a][0],-h,flip)!=i)abort();
  }
 }
 int count(int i,int j,int n){
  if(n==0)return i==j;
  int c=0;for(auto &a:to[i])c+=count(a[0],j,n-1);return c;
 }
 double lap(const Field&x,int i){
  double t=0;for(auto &a:to[i])t+=k*(x[i]-x[a[0]])+J*(x[i]-x[a[2]]);
  return t;
 }
 void advance(State &s,int n,double gam){
  Field av{},v{},B{},D{},F{},src{};
  double gn=g[n%4],gn1=g[(n+1)%4];
  for(int i=0;i<S;i+=M){
   double u=0;for(int l=i;l<i+M;l++)u+=s.u[l];
   for(int l=i;l<i+M;l++)av[l]=u/M;
  }
  for(int i=0;i<S;i++){
   double diff=lap(av,i)/C,t=gn*(av[i]-diff),f=1/sqrt(1+t*t);
   v[i]=s.u[i]-diff;B[i]=t*f;D[i]=gn*f*f*f;
   if(abs(eps*gn*s.u[i])>=1)abort();
  }
  for(int i=0;i<S;i+=M){
   double t=0;
   for(int l=i;l<i+M;l++){
    double den=0,z=0;
    for(auto &a:to[l])for(int h=0;h<2;h++){
     int j=a[h];double w=k*(h?.2:.8),r=v[l]-v[j];
     den+=w*r*r;z+=w*(B[l]+B[j])*r;
    }
    F[l]=z;t+=z+.5*D[l]*den;
   }
   double b=gn*(av[i]-lap(av,i)/C);
   for(int l=i;l<i+M;l++)src[l]=gam*t/M-pow(eps,4)*pow(b,5)/gn;
  }
  for(int i=0;i<S;i+=M){
   double avg=0;for(int l=i;l<i+M;l++)avg+=F[l];
   double f=src[i]-lap(src,i)/C-gam*avg/M;
   for(int l=i;l<i+M;l++)s.p[l]+=dt*(n?.5+.5:.5)*gn*gn/(eps*eps)*(-lap(s.u,l)+gam*F[l]+f);
  }
  for(int i=0;i<S;i++)s.u[i]+=dt*s.p[i]/(gn*gn1);
 }
};
#include <algorithm>
#include <random>
#include <fstream>
int main(int argc,char**argv){
 int seed=stoi(argv[1]); twist=stoi(argv[2]);int wrap=stoi(argv[3]);
 static Graph a(wrap);
 mt19937 rng(seed);
 vector<int> id(S);
 for(int i=0;i<S;i++)id[i]=i;
 shuffle(id.begin(),id.end(),rng);
 ofstream ans("key.txt");
 for(int i=0;i<S;i++){
  ans<<id[i]<<" ";
  for(int j=0;j<6;j++)ans<<id[a.to[i][j][0]]<<" ";
  ans<<id[i/M*M+(i+1)%M]<<"\n";
 }
 ans.close();
 ofstream f("inputs.bin",ios::binary);f.write((char*)&S,sizeof(int));
 for(int part=0;part<24;part++){
  vector<unsigned char> group(S);for(auto &v:group)v=rng()%32;
  f.write((char*)group.data(),S);
  for(int b=0;b<32;b++){
   State t{},r{};
   for(int i=0;i<S;i++)if(group[id[i]]==b){t.u[i]=.01;r.u[i]=-.01;}
   a.advance(t,0,.032);a.advance(r,0,.032);
   vector<int> data(S);
   for(int i=0;i<S;i++)data[id[i]]=lround(1e6*((t.u[i]-r.u[i])/.02-(group[id[i]]==b)));
   f.write((char*)data.data(),S*sizeof(int));
  }
 }
}
