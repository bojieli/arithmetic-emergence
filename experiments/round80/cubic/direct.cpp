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
 if(qi<0){
   // First and reference traveling waves are prepared on both initial slices.
   // Pull back along actual x,y steps in the reduced graph.
   qi=1;
   int m,aa,bb,rev,both,first,second;
   double eps;
   cin>>m>>eps>>aa>>bb>>rev>>both>>first>>second;
   for(int t=0;t<2;t++){
    double xr[5],xi[5],yr[5],yi[5];
    for(int x=0;x<5;x++)cin>>xr[x]>>xi[x]>>yr[x]>>yi[x];
    vector<double> f(L),g(L);
    for(int w=0;w<N;w++)for(int x=0;x<5;x++)for(int z=0;z<5;z++)for(int s=0;s<2;s++){
       int i=ix(w,x,z,s);
       double r=2*acos(-1.)*(double(m)*w/N+double(z)/5);
       double u=2*acos(-1.)*(double(2*m-1)*w/N+double(2*z)/5);
       f[i]=2*eps*(xr[x]*cos(r)-xi[x]*sin(r));
       g[i]=2*eps*(yr[x]*cos(u)+yi[x]*sin(u));
    }
    for(int w=0;w<N;w++)for(int x=0;x<5;x++)for(int z=0;z<5;z++)for(int s=0;s<2;s++){
       int xx=x,zz=z,ss=s;
       auto X=[&](int step){for(int u=0;u<aa;u++){xx=(xx+step+5)%5;ss=1-ss;}};
       auto Y=[&](int step){for(int u=0;u<bb;u++){zz=(zz+step*tw*xx+25)%5;ss=1-ss;}};
       if(rev){Y(1);X(1);Y(-1);X(-1);}else{X(1);Y(1);X(-1);Y(-1);}
       int i=ix(w,x,z,s),j=ix(w,xx,zz,ss);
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
 const double r=1-dt*dt*(.8-.2*log(A)),e[4]={1,r,r,1};
 long double acc=0,ini=0;
 for(int i=0;i<L;i++)ini+=a[i]-p[i];
 cout<<setprecision(17);
 for(int t=0;t<4*M;t++){
   double u=U[t%8],cur=.2*log(abs(u))-.8;
   long double src=0;
   for(int i=0;i<L;i++){
    const auto &j=adj[i];
    double v=a[i],bg=(i%2?-u:u);
    double lap=K*(a[j[0]]+a[j[1]]+a[j[2]]+a[j[3]]+a[j[4]]+a[j[5]]-6*v)+
       a[j[6]]+a[j[7]]+4*a[i^1]-6*v;
    double nl=.2*((bg+v)*log1p(v/bg)-v);
    src+=nl;
    p[i]=2*v-p[i]+dt*dt*(lap+cur*v+nl);
   }
   acc+=src*e[t%4];
   p.swap(a);
   if(t%4==3){
    long double wr=-ini,vr=0,vi=0;
    for(int i=0;i<L;i++)wr+=a[i]-p[i];
    for(int w=0;w<N;w++){
       long double s=0;
       for(int i=0;i<50;i++)s+=a[50*w+i];
       double phase=2*acos(-1.)*w*qi/N;
       vr+=s*cos(phase);vi-=s*sin(phase);
    }
    cout<<acc/((t+1)*L)<<" "<<wr/((t+1)*L*dt*dt)<<" "<<2*vr/L<<" "<<2*vi/L<<"\n";
   }
 }
}

