#include <random>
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

 int m,n,aa,bb,rev,common,mask,refshift;
 double eps;
 cin>>m>>n>>aa>>bb>>rev>>common>>mask>>refshift>>eps;
 const int ks[4]={m,2*m-1,n,2*n-2};
 for(int t=0;t<2;t++){
   for(int l=0;l<4;l++){
    int j=1+l%2;
    double re[5],im[5];
    for(int x=0;x<5;x++)cin>>re[x]>>im[x];
    if(!(mask&(1<<l)))continue;
    vector<double> v(L);
    for(int w=0;w<N;w++)for(int x=0;x<5;x++)for(int z=0;z<5;z++)for(int s=0;s<2;s++){
     double ang=2*acos(-1.)*((5*ks[l]*w+(j*z+(l==2?refshift:0))*N)%(5*N))/(5*N);
     v[ix(w,x,z,s)]=2*eps*(re[x]*cos(ang)-im[x]*sin(ang));
    }
    for(int w=0;w<N;w++)for(int x=0;x<5;x++)for(int z=0;z<5;z++)for(int s=0;s<2;s++){
     int xx=x,zz=z,ss=s;
     auto X=[&](int step){for(int i=0;i<aa;i++){xx=(xx+step+5)%5;ss=1-ss;}};
     auto Y=[&](int step){for(int i=0;i<bb;i++){zz=(zz+step*tw*xx+25)%5;ss=1-ss;}};
     if(l==0||common){
      if(rev){Y(1);X(1);Y(-1);X(-1);}else{X(1);Y(1);X(-1);Y(-1);}
     }
     (t?a:p)[ix(w,x,z,s)]+=v[ix(w,xx,zz,ss)];
    }
   }
 }
 if(!cin)return 1;
 for(int w=0;w<N;w++)for(int x=0;x<5;x++)for(int z=0;z<5;z++)for(int s=0;s<2;s++){
    int o=1-s;
    adj[ix(w,x,z,s)]={ix(w,x+1,z,o),ix(w,x-1,z,o),ix(w,x,z+tw*x,o),ix(w,x,z-tw*x,o),
    ix(w+1,x,z,o),ix(w-1,x,z,o),ix(w+5,x,z,o),ix(w-5,x,z,o)};
 }
 unsigned long long seed;cin>>seed;mt19937_64 rng(seed);vector<double> column(N);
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
   if(t<qi)continue;
   double bg=U[(t+1)%8];
   for(int w=0;w<N;w++)for(int i=50*w;i<50*w+50;i+=2){
    double pos=bg+a[i],neg=-bg+a[i+1];
    column[w]+=pos+neg;
   }
   if((t-qi)%8==7){
    for(int w=0;w<N;w++){
     // A sum of 400 independent Rademacher signs per column and frame.
     int signs=0;
     for(int j=0;j<6;j++)signs+=__builtin_popcountll(rng());
     signs+=__builtin_popcountll(rng()&65535);
     double vals[2]={column[w]/400.,(2*signs-400)/400.};
     cout.write((char*)vals,sizeof(vals));
     column[w]=0;
    }
   }
 }
}
