#include <cmath>
#include <cstdio>
#include <algorithm>
#include <vector>
#include <cassert>
using namespace std;
const double pi=acos(-1.),tau=2*pi,K0=.20890894205034987,r=.41524542946407314,eta=r+.04*(12*(1+K0)+.2),a=1+eta,b=1+1/eta,D=(a+b-2)*(a+b)/8;
double theta(double l){
 double u=.04*l,A=a-u,B=b-u,d=u*(a+b-2-u);
 return 2*asin(.5*sqrt(max(0.,d*(A+B+A*B))));
}
double sq(double t){return t*t;}
struct Stats{
 long double plus=0,cross=0,total=0,maxsingle=0;
 long long num=0,hits=0;
 double closest=pi;
 void add(double dist,double width,double w,double norm,double u,double v,int mult){
  if(dist>width)return;
  num+=mult;total+=mult*norm;
  plus+=mult*w*u;cross+=mult*w*v;
  maxsingle=max(maxsingle,(long double)(w*(u+v)));
  if(dist<1e-10)hits+=mult;
  if(w*(u+v)>1e-30)closest=min(closest,dist);
 }
};
void run(int n,double eps,int character){
 double K=K0*eps*eps,H=1+K0-K;
 int bands=character?5:1;
 vector<double> unit(n),fifth(n),vertex(n),lambda(n),alias(n);
 for(int j=0;j<n;j++){
  double q=tau*j/n;
  unit[j]=4*K*sq(sin(q/2));fifth[j]=4*H*sq(sin(2.5*q));
  vertex[j]=sq((character?0:K*sin(q))+5*H*sin(5*q));
  lambda[j]=unit[j]+fifth[j];alias[j]=2*cos(5*q);
 }
 double center[2]={theta(lambda[n/20]),.8*sqrt(D*(K+25*H))*pi/10};
 double width=tau/n;
 double vol=1./(n*n*n*double(bands));
 Stats data[2][4];
 vector<vector<double>> phase(bands,vector<double>(n));
 for(int x=0;x<=n/2;x++)for(int y=0;y<=x;y++){
  int mult=(x!=y?2:1)*(x>0&&x<n/2?2:1)*(y>0&&y<n/2?2:1);
  double plus=sq(vertex[x]-vertex[y]),cross=4*vertex[x]*vertex[y];
  for(int j=0;j<bands;j++){
   double l=lambda[x]+lambda[y];
   if(character){
    double c=cos(tau*character/5),s=sqrt(6+2*c);
    double ext[6]={-4,-sqrt(3+s),-sqrt(3-s),sqrt(3-s),sqrt(3+s),4};
    auto P=[&](double t){return t*((t*t-10)*t*t+15-10*c)-alias[x]-alias[y];};
    double l1=ext[j],h1=ext[j+1];assert(P(l1)*P(h1)<0);
    for(int i=0;i<50;i++){
     double z=(l1+h1)/2;
     if((j%2==0)==(P(z)<0))l1=z;else h1=z;
    }
    l=fifth[x]+fifth[y]+K*(4-(l1+h1)/2);
   }
   for(int z=0;z<n;z++)phase[j][z]=theta(l+lambda[z]);
  }
  for(int j=0;j<bands;j++)for(int m=0;m<bands;m++)for(int z=0;z<n;z++){
   double A=phase[j][z],B=phase[m][(n/20-z+n)%n];
   if(!A||!B)continue;
   double w=vol*.16/(A*B); // time per four ticks .8, 1/(4Omega Omega')
   double sum=A+B,delta=abs(A-B);
   for(int t=0;t<2;t++){
    double dist=abs(min(sum,tau-sum)-center[t]),diff=abs(delta-center[t]);
    if(j!=m){
     // Off-diagonal matrix elements of the common fifth-hop stress vanish.
     // Count kinematically allowed channels with a unit test vertex.
     data[t][3].add(dist,width,vol,vol,1,0,mult);
     data[t][3].add(diff,width,vol,vol,1,0,mult);
    }else{
     data[t][sum>pi?1:0].add(dist,width,w,vol,plus,cross,mult);
     data[t][2].add(diff,width,w,vol,plus,cross,mult);
    }
   }
  }
 }
 for(int t=0;t<2;t++)for(int j=0;j<(character?4:3);j++){
  auto &d=data[t][j];
  printf("%d %.4g %d %d %d %.11g %.11g %lld %.11Lg %.11Lg %.11Lg %.11Lg %lld %.11g\n",n,eps,character,t,j,center[t],width,d.num,d.total,d.plus,d.cross,d.maxsingle,d.hits,d.closest);
 }
 fflush(stdout);
}
int main(){
 puts("L epsilon character target channel theta width count count_norm plus cross max_term exact_count closest_weighted");
 for(double eps:{1.,.25})for(int n:{20,40,80,160,320})for(int j:{0,1,2})run(n,eps,j);
}
