#include <iostream>
#include <vector>
#include <cmath>
#include <iomanip>
using namespace std;
constexpr double K0=.20890894205034952,W=1+K0,C=12*W,gam=.032;
struct Record{int n,law,r,p,u,q,v;double amp,e[5];};
double simulate(const Record&d){
 int N=100*d.n,M=d.r?1:N,X=d.r?5:1,V=X*M*N,A=V*X;
 double K=K0/(d.n*d.n),tau=2*M_PI/N;
 int hop=d.law?4:5;
 vector<double> field(A),mode(A),bias(A),out(A),avg(V),shift(V),B(V),src(V);
 for(int z=0;z<X;z++)for(int y=0;y<M;y++)for(int w=0;w<N;w++)for(int x=0;x<X;x++){
  int i=x+X*(w+N*y)+V*z;double u=tau*(d.p*w+d.u*y)+2*M_PI*z*d.r/5,v=tau*(d.q*w+d.v*y);
  mode[i]=d.e[x]*cos(u);bias[i]=cos(v);out[i]=d.e[x]*cos(u+v);
 }
 auto edge=[&](int i,int h,int a){
  int x=i%X,w=i/X%N,y=i/(X*N)%M,z=i/V;
  if(a==0)return i+X*((w+h+N)%N-w);
  if(!d.r)return i+X*N*((y+h+N)%N-y);
  if(a==1)return i+V*((z+x*h+50)%5-z);
  return i+(x+h+5)%5-x;
 };
 auto lap=[&](const vector<double>&g,int i){
  double t=0.;
  for(int a=0;a<(d.r?3:2);a++)for(int h:{1,-1,5,-5})t+=(abs(h)==1?K:W-K)*(g[i]-g[edge(i,h,a)%V]);
  return t;
 };
 long double mixed=0.,norm=0.;
 for(double x:out)norm+=x*x;
 for(int s:{-1,1})for(int t:{-1,1}){
  fill(avg.begin(),avg.end(),0.);
  for(int i=0;i<A;i++){field[i]=d.amp*(s*mode[i]+2*t*bias[i]);avg[i%V]+=field[i]/X;}
  for(int i=0;i<V;i++){
   shift[i]=lap(avg,i)/C;double u=avg[i]-shift[i];B[i]=u/sqrt(1+u*u);
  }
  long double projected=0.;
  for(int i=0;i<V;i++){
   double F=0.;
   for(int j=i;j<A;j+=V){
    double b=0.,m=0.;
    for(int a=0;a<(d.r?3:2);a++)for(int h:{1,-1,hop,-hop}){
     int l=edge(j,h,a),y=l%V;
     double diff=(field[j]-shift[i])-(field[l]-shift[y]);
     double w=d.law?(abs(h)==1?.8:.2)*K:(abs(h)==1?K:W-K);
     b+=w*(B[i]+B[y])*diff;m+=.5*w*diff*diff;
    }
    if(d.r)projected+=out[j]*gam*b;
    else F+=gam*(b+pow(1-B[i]*B[i],1.5)*m);
   }
   if(!d.r)src[i]=F-pow((avg[i]-shift[i])/d.n,4)*(avg[i]-shift[i]);
  }
  if(!d.r)for(int i=0;i<V;i++)projected+=out[i]*(src[i]-lap(src,i)/C);
  mixed+=s*t*projected;
 }
 return mixed*d.n*d.n/(8*gam*d.amp*d.amp*norm*W*pow(2*M_PI/20,2));
}
int main(){
 int n;cin>>n;cout<<setprecision(17);
 for(int i=0;i<n;i++){
  Record d;cin>>d.n>>d.law>>d.r>>d.p>>d.u>>d.q>>d.v>>d.amp;
  for(double&v:d.e)cin>>v;
  cout<<simulate(d)<<"\n";
 }
}
