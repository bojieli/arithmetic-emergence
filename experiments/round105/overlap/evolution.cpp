// Counter quotient w-zL mod 5L, exact for these initial fields.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <fstream>
using namespace std;
const int X=50,Y=25;
static double f(double v){return v==0?0:.004*v*log(max(1.e-100,v*v));}
static double df(double v,double d){
 if(!d)return 0;
 if(abs(d)<.25*abs(v) && abs(v)>2e-50)
   return .008*(d*log(abs(v))+(v+d)*log1p(d/v));
 return f(v+d)-f(v);
}
static double d2(double b,double x,double y){
 if(x==0 || y==0)return 0;
 if(abs(y)>abs(x))swap(x,y);
 if(abs(x)<.25*abs(b) && abs(b)>2e-50)
  return .008*(b*log1p(-(x/(b+x))*(y/(b+y)))+x*log1p(y/(b+x))+y*log1p(x/(b+y)));
 return df(b+x,y)-df(b,y);
}
int main(int argc,char **argv){
 const int L=atoi(argv[1]),a=atoi(argv[2]),b=atoi(argv[3]),offset=atoi(argv[4]),H=atoi(argv[5]),N=L*5;
 const int d=(b%2)?b+5:b;
 const double tau=2*acos(-1.);
 auto id=[=](int x,int y,int w){return (((x+X)%X)*Y+(y+Y)%Y)*N+(w+N*11)%N;};
 vector<array<int,6>> adj(X*Y*N);
 vector<double> base(X*Y*N),pilot(base),data(base),mix(base),full(base);
 vector<double> vb(base),vp(base),vd(base),vm(base),vf(base);
 for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int w=0;w<N;w++){
    int i=id(x,y,w);
    auto& z=adj[i];
    z={id(x-1,y,w),id(x+1,y,w),id(x,y-1,w+x*L),id(x,y+1,w-x*L),id(x,y,w-1),id(x,y,w+1)};
    auto wave=[=](int n,int j=0){return .25*cos(tau*double((n*w+L*j+N*40)%N)/N+.342);};
    if(y==d)base[i]=.25*cos(tau*double((3*w)%N)/N+.731);
    if(y==0 && x==a)data[i]=wave(4,offset);
    if(y==0 && x==20)pilot[i]=wave(34);
    if(y==0 && x==35)pilot[i]=wave(-26);
    full[i]=base[i]+pilot[i]+data[i];
 }
 ofstream trace(string(argv[6])+".bin",ios::binary);
 ofstream contacts(string(argv[6])+".sites",ios::binary);
 const int first=(min(15+a,20-a)+1)/2;
 for(int t=0;t<=H;t++){
   vector<double> profiles(2*L,0.);
   long double diff=0;
   for(int i=0;i<int(full.size());i++){
    int w=i%L;
    profiles[w]+=mix[i]/5;
    profiles[L+w]+=full[i]/5;
    if(t==first && pilot[i] && data[i]){
      double row[4]={double(w),base[i],pilot[i],data[i]};
      contacts.write((char*)row,sizeof(row));
    }
    auto update=[&](const vector<double>&u,double old){
      auto &j=adj[i];
      return 1.72*u[i]-old+.04*(u[j[0]]+u[j[1]]+u[j[2]]+u[j[3]]+u[j[4]]+u[j[5]]);
    };
    double B=base[i],D=data[i],P=pilot[i],M=mix[i];
    vb[i]=update(base,vb[i])+f(B);
    vp[i]=update(pilot,vp[i])+df(B,P);
    vd[i]=update(data,vd[i])+df(B,D);
    vm[i]=update(mix,vm[i])+df(B+P+D,M)+d2(B,P,D);
    vf[i]=update(full,vf[i])+f(full[i]);
   }
   trace.write((char*)profiles.data(),profiles.size()*sizeof(double));
   base.swap(vb);pilot.swap(vp);data.swap(vd);mix.swap(vm);full.swap(vf);
 }
}
