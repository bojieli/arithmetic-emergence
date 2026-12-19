#include <cmath>
#include <complex>
#include <cstdio>
#include <vector>
using namespace std;
using Z=complex<double>;
struct Wave{int k,i,j;double a,b,c,d;};
struct Op{double ell,T,R[4],scale,b,c,e;};
struct Pair{int i,j;double K;};
void solve(int id,int n,int N,double g,Wave *w){
   int bit[4]={0,0,1,2};
   int idx[16]={}; Op o[16]={};Z X[16]={},P[16]={},Y[16]={};
   vector<Pair> pairs[16];
   double h=.2/n,f0=.2*log(84.79318771573914)-.8,f1=-f0/(1+.04*f0);
   double K=.20890894205034952/(n*n),H=1.20890894205034952-K;
   for(int s=1;s<15;s++){
      for(int i=0;i<4;i++)if(s&(1<<i))idx[s]+=w[bit[i]].k;
      double p=acos(-1.)*idx[s]/N;
      Op &v=o[s];v.ell=12*(K*pow(sin(p),2)+H*pow(sin(5*p),2));v.T=1-v.ell/(12*1.20890894205034952);
      double a=1,b=0,c=0,d=1;
      for(int j=0;j<4;j++){
         double z=2+.04*((j==0||j==3?f0:f1)-v.ell);
         v.R[j]=z;
         double A=z*a-c,B=z*b-d;c=a;d=b;a=A;b=B;
      }
      double theta=acos((a+d)/2);v.scale=theta/(8*h*h*sin(theta));v.b=b;v.c=c;v.e=d-a;
      for(int i=(s-1)&s;i;i=(i-1)&s){
        int j=s^i;
        if(i<j)pairs[s].push_back({i,j,g*o[i].T*o[j].T*v.T*(o[i].ell+o[j].ell+v.ell)});
      }
      int m=-1;
      switch(s){
         case 1:case 2:m=0;break;
         case 4:m=1;break;case 8:m=2;break;
         case 3:m=3;break;case 5:case 6:m=4;break;
         case 9:case 10:m=5;break;case 12:m=6;break;
      }
      if(m>=0){
         double a=(s==3?2.:1.);
         X[s]=a*Z(w[m].a,w[m].b);P[s]=a*Z(w[m].c,w[m].d);
      }
   }
   auto obs=[&](int order){
      Z total=0.;
      for(int i=1;i<8;i++){
         int j=i^15;
         if((__builtin_popcount(i)==2)!=(order==2))continue;
         Op v=o[i];
         total+=v.scale*(2*v.c*X[i]*X[j]-2*v.b*P[i]*P[j]+v.e*(P[i]*X[j]+X[i]*P[j]));
      }
      return total.real();
   };
   double f=obs(1),q=obs(2);
   for(int t=1;t<=524288;t++){
      for(int i=1;i<15;i++){
         Z force=0.;
         for(auto u:pairs[i])force+=u.K*X[u.i]*X[u.j];
         Y[i]=o[i].R[(t-1)%4]*X[i]-P[i]+.04*force;
      }
      for(int i=1;i<15;i++){P[i]=X[i];X[i]=Y[i];}
      if(t>=4&&!(t&(t-1)))printf("%d %d %.17g %.17g\n",id,t/4,obs(1)-f,obs(2)-q);
   }
   fflush(stdout);
}
int main(){
   int id,n,N;double g;Wave w[7];
   while(scanf("%d%d%d%lf",&id,&n,&N,&g)==4){
      for(auto &v:w)if(scanf("%d%d%d%lf%lf%lf%lf",&v.k,&v.i,&v.j,&v.a,&v.b,&v.c,&v.d)!=7)return 1;
      solve(id,n,N,g,w);
   }
}
