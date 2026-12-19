// Exact symmetry reduction on x mod 5, z mod 5, w mod N and (-1)^(x+y+w).
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
using namespace std;
const double A=84.79318771573914,B=35.209983648649875,K=.20890894205034952,dt=.2;
const double U[8]={A,B,-B,-A,-A,-B,B,A};
int main() {
 int N,tw,M,qi;
 if(!(cin>>N>>tw>>M>>qi))return 1;
 const int L=N*50;
 auto ix=[=](int w,int x,int z,int s){return (((w+N)%N*5+(x+5)%5)*5+(z+25)%5)*2+s;};
 vector<double> a(L),p(L);
 vector<array<int,8>> adj(L);
 int special=-1;
 if(qi<0){
   // First and reference traveling waves are prepared on both initial slices.
   // Pull back along actual x,y steps in the reduced graph.
   qi=1;
   int m,aa,bb,rev,both,first,second;
   double eps;
   cin>>m>>eps>>aa>>bb>>rev>>both>>first>>second;
   if(N%5==0)special=(N-((2*N/5)*(aa*bb%5))%N)%N;
   for(int t=0;t<2;t++){
    double xr[5],xi[5],yr[5],yi[5];
    for(int x=0;x<5;x++)cin>>xr[x]>>xi[x]>>yr[x]>>yi[x];
    vector<double> f(L),g(L);
    for(int w=0;w<N;w++)for(int x=0;x<5;x++)for(int z=0;z<5;z++)for(int s=0;s<2;s++){
       int i=ix(w,x,z,s);
       double r=2*acos(-1.)*((5*m*w+z*N)%(5*N))/(5*N);
       double u=2*acos(-1.)*((5*(2*m-1)*w+2*z*N)%(5*N))/(5*N);
       f[i]=2*eps*(xr[x]*cos(r)-xi[x]*sin(r));
       g[i]=2*eps*(yr[x]*cos(u)+yi[x]*sin(u));
    }
    for(int w=0;w<N;w++)for(int x=0;x<5;x++)for(int z=0;z<5;z++)for(int s=0;s<2;s++){
       auto path=[&](int aa,int bb){
       int xx=x,zz=z,ss=s;
       auto X=[&](int step){for(int u=0;u<aa;u++){xx=(xx+step+5)%5;ss=1-ss;}};
       auto Y=[&](int step){for(int u=0;u<bb;u++){zz=(zz+step*tw*xx+25)%5;ss=1-ss;}};
       if(rev){Y(1);X(1);Y(-1);X(-1);}else{X(1);Y(1);X(-1);Y(-1);}
       return ix(w,xx,zz,ss);
       };
       int i=ix(w,x,z,s),j=path(aa,bb);
       if(!w)for(int ax=0;ax<5;ax++)for(int by=0;by<5;by++)
         if(path(ax,by)!=path(1,ax*by%5))return 5;
       (t?a:p)[i]=first*f[j]+second*g[both?j:i];
    }
   }
 }else{
   for (auto &r:p)cin>>r;
   for (auto &r:a)cin>>r;
 }
 if(!cin)return 1;
 for(int w=0;w<N;w++)for(int x=0;x<5;x++)for(int z=0;z<5;z++)for(int s=0;s<2;s++){
    int o=1-s;
    adj[ix(w,x,z,s)]={ix(w,x+1,z,o),ix(w,x-1,z,o),ix(w,x,z+tw*x,o),ix(w,x,z-tw*x,o),
    ix(w+1,x,z,o),ix(w-1,x,z,o),ix(w+5,x,z,o),ix(w-5,x,z,o)};
 }
 for(int t=0;t<4*M;t++){
   double u=U[t%8],cur=.2*log(abs(u))-.8;

   for(int i=0;i<L;i++){
    const auto &j=adj[i];
    double v=a[i],bg=(i%2?-u:u);
    double lap=K*(a[j[0]]+a[j[1]]+a[j[2]]+a[j[3]]+a[j[4]]+a[j[5]]-6*v)+
       a[j[6]]+a[j[7]]+4*a[i^1]-6*v;
    double nl=.2*((bg+v)*log1p(v/bg)-v);

    p[i]=2*v-p[i]+dt*dt*(lap+cur*v+nl);
   }

   p.swap(a);
   double obs[1200]; int count=0;
   for(int j=0;j<5+(special>=0);j++){
      int center=j<5?(j*N/5):special;
      for(int i=-1;i<=2;i++){
       int w=(center+i+N)%N;
       for(int x=0;x<5;x++)for(int z=0;z<5;z++)for(int s=0;s<2;s++){
        obs[count++]=(s?-U[(t+1)%8]:U[(t+1)%8])+a[ix(w,x,z,s)];
       }
      }
   }
   cout.write((const char*)obs,sizeof(double)*count);
 }
}

