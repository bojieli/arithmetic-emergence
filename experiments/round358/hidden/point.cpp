#include <array>
#include <cmath>
#include <iostream>
#include <vector>
#include <string>
#include <iomanip>
using namespace std;
using Cell=array<double,5>;
struct Edge { int j,rot;double m,w; };
void run(int n,int d,const string& label,double A,bool nonlinear){
 int V=n*n*n;
 const double K0=.20890894205034952,K=K0/(d*d),H=1+K0-K,C=12*(1+K0);
 vector<Cell> u(V),p(V);
 vector<double> a(V),s(V),F(V);
 u[0][0]=p[0][0]=A;
 auto edge=[=,&label](int i,int axis,int h){
  int stride=axis==0?1:axis==1?n:n*n;
  int c=i/stride%n;
  int j=i+((c+n+h)%n-c)*stride;
  return Edge{j,axis==1?(25+h*(label[i%5]-'0'))%5:0,abs(h)==1?K:abs(h)==5?H:0.,abs(h)==1?.8*K:abs(h)==4?.2*K:0.};
 };
 auto filter=[&](const vector<double>& y,int i){
  double v=0.;
  for(int axis=0;axis<3;axis++)for(int h:{1,-1,5,-5}){auto e=edge(i,axis,h);v+=e.m*y[e.j];}
  return .5*y[i]+v/C;
 };
 for(int t=0;t<4;t++){
  double gain=1.968+.008*log(t==1||t==2?35.209983648649875:84.79318771573914);
  for(int i=0;i<V;i++){
   double sum=0.;for(double x:u[i])sum+=x;a[i]=.2*sum;
  }
  for(int i=0;i<V;i++)s[i]=filter(a,i);
  for(int i=0;i<V;i++){
   Cell L{},G{};
   double U=0,E=0,z=s[i],inv=1./sqrt(1+z*z);
   for(int axis=0;axis<3;axis++)for(int h:{1,-1,4,-4,5,-5}){
    auto e=edge(i,axis,h);
    double v=s[e.j],b=z*inv+v/sqrt(1+v*v),ds=z-v,da=a[i]-a[e.j];
    U+=e.m*b*ds;E+=.5*e.m*ds*ds;
    for(int l=0;l<5;l++){
     double q=u[i][l]-u[e.j][(l+e.rot)%5],dc=q-da;
     L[l]+=e.m*q;G[l]+=e.w*b*dc;E+=.1*e.w*dc*dc;
    }
   }
   F[i]=nonlinear?.032*(U+inv*inv*inv*E)-z*z*z*z*z/(d*d*d*d):0.;
   for(int l=0;l<5;l++)p[i][l]=gain*u[i][l]-p[i][l]+.04*(-L[l]+(nonlinear?.032*G[l]:0));
  }
  for(int i=0;i<V;i++){
   double q=.04*filter(F,i);for(double&x:p[i])x+=q;
  }
  p.swap(u);
 }
 cout<<n<<' '<<d<<' '<<label<<' '<<(nonlinear?A:0.);
 for(int i:{n+1,2*n-1,n+2})for(double x:u[i])cout<<' '<<x/A;
 cout<<'\n';
}
int main(){
 cout<<setprecision(17);
 for(int n:{10,65})for(int d:{1,8,16,19,32}){
  for(int j=0;j<625;j++){
   string tag="00000";int k=j;
   for(int t=4;t>=1;t--){tag[t]=char('0'+k%5);k/=5;}
   if((d==16||d==19)&&tag!="01234"&&tag!="01001")continue;
   if(n==65&&string("00000 01234 02413 03142 04321 01001 01214 01414 01034 04221 01324 04121").find(tag)==string::npos)continue;
   run(n,d,tag,1.,false);
   for(double A:{.001,-.001,.1,-.1,1.e-7})run(n,d,tag,A,true);
  }
  cerr<<n<<' '<<d<<'\n';cout.flush();
 }
}
