// Independent C++17 implementation. Only neutral histories and neutral spatial sums go to stdout.
#include <cmath>
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
constexpr int X=40,Y=40,P=60,H=X*Y*P;
constexpr double k=.20890894205034952*1.00022,A=84.79318771573914;
const double tau=2*acos(-1.);
int mod(int n,int m){return (n%m+m)%m;}
int id(int x,int y,int w){return mod(x,X)+X*(mod(y,Y)+Y*mod(w,P));}
struct Stencil{int nbr[12];};
int main(){
 vector<Stencil>links(5*H);
 vector<double> u(5*H),v(u.size()),f(H);
 double g=0;
 for(int w=0;w<P;w++)for(int y=0;y<Y;y++)for(int x=0;x<X;x++){
   int i=id(x,y,w);
   // Unseen off-center positive source on a small torus with an extra displaced lobe.
   f[i]=exp(4*cos(tau*(x-7)/X)+3*cos(tau*(y-14)/Y)+5*cos(tau*(w-31)/P))
       +exp(4*cos(tau*(x+6)/X)+3*cos(tau*(y-8)/Y)+4*cos(tau*(w-5)/P));
   g+=f[i]*.008;
   for(int z=0;z<5;z++){
     int a=i+H*z;
     u[a]=v[a]=(x+y+w)%2?-A:A;
     int j=0;
     for(int step:{1,5})for(int r:{-step,step}){
       links[a].nbr[j++]=id(x+r,y,w)+z*H;
       links[a].nbr[j++]=id(x,y+r,w)+mod(z+2*x*r,5)*H;
       links[a].nbr[j++]=id(x,y,w+r)+z*H;
     }
   }
 }
 for(auto& z:f)z*=1.8/g;
 auto step=[&](vector<double>&c,vector<double>&p,int t){
   double drive=t==49?.938:min(1.,t/16.);
   for(int a=0;a<5*H;a++){
     double d=c[a],val=d*(.1*log(max(1e-100,d*d))-1)+drive*f[a%H];
     for(int j=0;j<12;j++)val+=(j<6?k:1.)*(c[links[a].nbr[j]]-d);
     p[a]=2*d-p[a]+.04*val;
   }
   swap(c,p);
 };
 for(int t=0;t<48;t++)step(u,v,t);
 for(int row=0;row<36;row++){
   int code=(17*row+7)%36,a=code/6-1,b=code%6-1;
   vector<double>c=u,p=v;
   const int sep[5]={10,6,2,-2,-6};
   for(int w=0;w<P;w++)for(int x=0;x<X;x++)for(int z=0;z<5;z++){
      if(x%5==a)c[id(x,12,w)+H*z]+=10*cos(tau*(4.*w/P+z/5.));
      if(b>=0)c[id(x,12+sep[b],w)+H*z]+=10*cos(tau*(3.*w/P+2*z/5.));
   }
   vector<vector<double>> means(4,vector<double>(H));
   for(int t=-1;t<=2;t++){
     const auto&r=t<0?p:c;
     for(int i=0;i<H;i++){
       long double y=0;
       for(int z=0;z<5;z++)y+=r[i+H*z];
       means[t+1][i]=y/5;
     }
     if(t==0||t==1)step(c,p,48+t);
   }
   vector<double>stream;
   for(int y:{8,16,7,11,13,17})for(int w=0;w<P;w++)for(int x=0;x<X;x++){
     int i=id(x,y,w);
     for(auto& t:means)stream.push_back(t[i]);
     for(int t:{1,2})for(int step:{1,5}){
       double lap=0;
       for(int j:{-step,step})for(int n:{id(x+j,y,w),id(x,y+j,w),id(x,y,w+j)})lap+=means[t][n]-means[t][i];
       stream.push_back(lap);
     }
   }
   fwrite(stream.data(),sizeof(double),stream.size(),stdout);
 }
}
