#include <cmath>
#include <cstdio>
#include <vector>
#include <array>
using namespace std;
constexpr double K0=.20890894205034952,C=12*(1+K0),h=.2;
using q5=array<double,5>;
void test(int n,int d,double g,int bg,double amp,double ratio,int twist) {
 int V=n*n*n;
 double K=K0/(d*d),H=1+K0-K,order=0,unit=0,first=0;
 auto site=[=](int x,int y,int w){return (x+n)%n+n*((y+n)%n+n*((w+n)%n));};
 int home=site(3,1,2);
 vector<q5>q(V),p(V);
 vector<double>u(V),S(V),src(V),b[5];
 double c[5];
 for(int z=0;z<5;z++) c[z]=cos(2*M_PI*z/5);
 for(int i=0;i<V;i++)for(int z=0;z<5;z++){
  int x=i%n,y=i/n%n,w=i/n/n;
  double bias=bg==2?.03*c[x%5]+.02*c[(y+w)%5]:.05*bg;
  q[i][z]=bias+(i==home?amp*(c[z]+ratio*c[2*z%5]):0.);
 }
 p=q;
 auto loc=[=](int i,int a,int j){
  int v=a==0?1:a==1?n:n*n;
  return i+v*((i/v%n+j+n)%n-i/v%n);
 };
 auto filter=[&](const vector<double>&v,int i){
  double s=0;
  for(int a=0;a<3;a++)for(int j:{-1,1})s+=K*v[loc(i,a,j)]+H*v[loc(i,a,5*j)];
  return .5*v[i]+s/C;
 };
 printf("%d %d %.3g %d %.3g %.3g %d",n,d,g,bg,amp,ratio,twist);
 for(int t=0;t<5;t++){
  double f=-.8+.2*log(t%4==1||t%4==2?35.209983648649875:84.79318771573914);
  for(int i=0;i<V;i++){u[i]=0;for(double a:q[i])u[i]+=a/5;}
  b[t].resize(V);
  for(int i=0;i<V;i++){
   S[i]=filter(u,i);
   b[t][i]=S[i]/sqrt(1+S[i]*S[i]);
  }
  double diagonal=0;
  for(int i=0;i<V;i++){
   q5 force={};
   double neutral=0,energy=0;
   for(int a=0;a<3;a++)for(int j:{-5,-4,-1,1,4,5}){
    int l=loc(i,a,j),o=a==1?(25+j*(i%5)*twist)%5:0;
    double w=abs(j)==1?.8*K:abs(j)==4?.2*K:0.;
    double weight=(abs(j)==1?K:abs(j)==5?H:0.)-g*w*(b[t][i]+b[t][l]);
    if(i==home)diagonal+=weight;
    neutral+=w*(b[t][i]+b[t][l])*(S[i]-S[l]);
    for(int z=0;z<5;z++){
     double delta=q[i][z]-q[l][(z+o)%5];
     double charged=delta-(u[i]-u[l]);
     force[z]-=(abs(j)==1?K:abs(j)==5?H:0.)*delta;
     force[z]+=g*w*(b[t][i]+b[t][l])*charged;
     double m=charged+S[i]-S[l];
     energy+=w*m*m/10;
    }
   }
   for(int z=0;z<5;z++)p[i][z]=2*q[i][z]-p[i][z]+h*h*(f*q[i][z]+force[z]);
   src[i]=g*(neutral+energy/pow(1+S[i]*S[i],1.5))-pow(S[i],5)/pow(d,4);
  }
  for(int i=0;i<V;i++){
   double v=h*h*filter(src,i);
   for(double &a:p[i])a+=v;
  }
  p.swap(q);
  if(!t)first=1+h*h*(f-diagonal);
  for(int r=1;r<=2;r++){
   double ret=0;
   for(int z=0;z<5;z++)ret+=q[home][z]*c[z*r%5]*.4;
   printf(" %.17g",ret/(amp*(r==1?1:ratio)));
  }
 }
 for(int a:{0,1})for(int j:{-4,-1,1,4})for(int k:{-4,-1,1,4}){
  int i=home;double term=twist*.5*sqrt(5.);
  for(int t=0;t<4;t++){
   int step=(t%2?k:j)*(t<2?1:-1);
   int l=loc(i,(a+t)%2,step);
   term*=h*h*K*((abs(step)==1?1.:0.)-g*(abs(step)==1?.8:.2)*(b[t][i]+b[t][l]));
   i=l;
  }
  order+=term;
  if(abs(j)==1&&abs(k)==1)unit+=term;
 }
 printf(" %.17g %.17g %.17g\n",first,order,unit);
}
int main(){
 for(int d:{1,2,3}){
  for(int bg:{0,1,-1,2})for(double a:{.002,.1})test(25,d,.032,bg,a,1.,1);
  test(25,d,.032,2,.10,.5,1);
  test(25,d,.032,2,.10,.5,0);
  test(25,d,0,0,.10,1.,1);
 }
 for(int bg:{0,2})test(45,1,.032,bg,.1,1.,1);
}
