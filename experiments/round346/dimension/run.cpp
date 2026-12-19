#include <vector>
#include <algorithm>
#include <iostream>
#include <iomanip>
#include <cmath>
#include <cassert>
using namespace std;
constexpr double K=.20890894205034952,B=1+K,b=.0033339821809092386,a=4.406626198788042e-6;
const double pi=acos(-1.),eta=1+.04*(.2*log(84.79318771573914)-.8),m=2+eta+1/eta;
double s2(double y){double x=y*(1+y*(-b+y*(a-y*.00004))),t=x/25;return x*.01*(m-2-t)*(2*m-(m+2)*t+t*t);}
double sq(double x){return x*x;}
const int fact[]={1,1,2,6,24,120};
double gain(double y){
 double t=.04*y*(1+y*(-b+y*(a-y*.00004)));
 double x=1+eta-t,z=1+1/eta-t;
 return x*z*z-x-z;
}
struct Node{double y,k;int count;};
struct Job{
 int D,n,M,J,N,C,d;
 double alpha,vmax,cut;
 double raw=0,rawlate=0,freeE=0;double sum=0,late=0,dip=0,total=0,bound=0;
 vector<Node> v,w;
 Job(int D,int n,int M,int J,int N,bool scale,int C):D(D),n(n),M(M),J(J),N(N),C(C),d(D-(C>1)),alpha(scale?3./D:1.){
  vmax=alpha*D*(B*(4+16./12+64./90)+4*K);
  v=nodes(N); w=nodes(C);
  total=pow(double(N),d)*C;
 }
 vector<Node> nodes(int size){
  vector<Node> z;
  for(int i=0;i<=size/2;i++){
   double p=i*2*pi/size,t=4*sq(sin(2.5*p));
   double q[]={-231,2016,-9240,73920,13860,-2464,264};
   double A=0;for(int j=-3;j<=3;j++)A+=4*q[j+3]*sq(sin((1-5*j)*p*.5))/78125;
   z.push_back({alpha*(B*t*(1+t*(1./12+t/90))+K*A/(n*n)),4*sq(sin(.5*p)),(i==0||2*i==size)?1:2});
  }
  sort(z.begin(),z.end(),[](Node l,Node r){return l.y<r.y;});return z;
 }
 double level(double r){
  // sin(theta/2) monotone up to the turn and larger on the remaining tail than at this cutoff
  double lo=0,hi=min(vmax,17.);
  if(r*r>=s2(vmax)||r*r>=s2(hi))return vmax+1;
  for(int j=0;j<64;j++){double m=(lo+hi)/2;if(s2(m)<r*r)lo=m;else hi=m;}
  return hi+1.e-12;
 }
 double frac(const vector<Node>& z,int size,double r){
  int count=0;for(auto p:z)if(p.y<=r)count+=p.count;
  return double(count)/size;
 }
 void gather(double y,double k,int start,int mult,int repeats,int rem){
  if(!rem){
   double s=sqrt(s2(y)),ang=asin(s);
   double pulse=s==0?1:sin(M*ang)/(M*s);
   double q=1;for(int j=0;j<J;j++)q*=pulse*pulse;
   double weight=mult*q;
   sum+=weight;dip+=weight*k/d;
   double sn=2*s*sqrt(1-s*s),delay=s==0?J+2:sin(2*(J+2)*M*ang)/(M*sn);
   const double g=gain(y)/gain(0);
   late+=weight*delay;
   raw+=weight*g;
   rawlate+=weight*delay*g;
   freeE+=weight*g*(s==0?1:2*ang/sn);
   return;
  }
  for(int i=start;i<int(v.size());i++){
   auto u=v[i];if(y+rem*u.y>cut)return;
   int r=i==start?repeats+1:1;
   gather(y+u.y,k+u.k,i,mult*u.count/r,r,rem-1);
  }
 }
 void run(bool full=false){
  double threshold=5.;
  cut=full?vmax+1:level(threshold/M);
  if(!full)for(double r=threshold;r<M;r*=1.2){
    double t=level(r*1.2/M);
    bound+=pow(r,-2*J)*pow(frac(v,N,t),d)*frac(w,C,t);
  }
  for(auto x:w)if(x.y<=cut)gather(x.y,0,0,x.count*fact[d],0,d);
  cout<<D<<" "<<n<<" "<<M<<" "<<J<<" "<<N<<" "<<C<<" "<<alpha<<" "<<sum/total<<" "<<late/sum<<" "<<dip/total<<" "<<bound<<" "<<raw/total<<" "<<rawlate/raw<<" "<<freeE/total<<endl;
 }
};
int main(){
 cout<<setprecision(16);
 for(int D=2;D<=5;D++){
  for(int M:{64,128,256})Job(D,1,M,12,40*M,true,1).run();
  Job(D,1,128,12,60*128,true,1).run();
 }
 for(int M:{64,128,256}){
  Job(2,1,M,12,40*M,false,1).run();
  Job(3,1,M,10,40*M,false,1).run();
  Job(4,1,M,12,40*M,true,10).run();
 }
 for(int n:{4,16})for(int M:{32,64,128,256})Job(3,n,M,12,40*M,true,1).run();
 // Longer periods after discovering early periodic returns
 for(int D=2;D<=5;D++){
   for(int M:{64,128,256})Job(D,1,M,12,160*M,true,1).run();
   Job(D,1,128,12,200*128,true,1).run();
 }
 for(int M:{64,128,256}){
   Job(2,1,M,12,160*M,false,1).run();
   Job(3,1,M,10,160*M,false,1).run();
   Job(4,1,M,12,160*M,true,10).run();
 }
 for(int n:{4,16})for(int M:{32,64,128,256})Job(3,n,M,12,160*M,true,1).run();
 Job(2,1,3,4,20,true,1).run(true);
}
