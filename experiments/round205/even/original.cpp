#include "tile.inc"
#include <vector>
constexpr int S=10000;
using Field=array<double,S>;
struct State {Field u{},p{};};
constexpr double eps=.125,dt=.025,k=K*eps*eps,J=1+K-k;
int no(int x,int y,int w,int z){return (((x+20)%20*10+(y+10)%10)*10+(w+10)%10)*5+(z+50)%5;}
int step(int i,int a,int flip){
 int x=i/500,y=i/50%10,w=i/5%10,z=i%5;
 if(abs(a)==1)x+=a;
 if(abs(a)==2){y+=a/2;z+=x*(a/2);}
 if(abs(a)==3){w+=a/3;if(w<0||w>=10)x+=10*flip;}
 return no(x,y,w,z);
}
struct Graph {
 int to[S][6][3];
 Graph(int flip){
  for(int i=0;i<S;i++)for(int a=0;a<6;a++){
   int j=i,h=(a%2?-1:1)*(1+a/2);
   for(int t=1;t<=5;t++){
    j=step(j,h,flip);if(t==1||t>=4)to[i][a][t==1?0:t-3]=j;
   }
   auto parity=[](int l){return (l/500+l/50%10+l/5%10)%2;};
   if(parity(i)==parity(to[i][a][0])||parity(i)==parity(to[i][a][2]))abort();
   if(step(to[i][a][0],-h,flip)!=i)abort();
  }
 }
 int count(int i,int j,int n){
  if(n==0)return i==j;
  int c=0;for(auto &a:to[i])c+=count(a[0],j,n-1);return c;
 }
 double lap(const Field&x,int i){
  double t=0;for(auto &a:to[i])t+=k*(x[i]-x[a[0]])+J*(x[i]-x[a[2]]);
  return t;
 }
 void advance(State &s,int n,double gam){
  Field av{},v{},B{},D{},F{},src{};
  double gn=g[n%4],gn1=g[(n+1)%4];
  for(int i=0;i<S;i+=5){
   double u=0;for(int l=i;l<i+5;l++)u+=s.u[l];
   for(int l=i;l<i+5;l++)av[l]=u/5;
  }
  for(int i=0;i<S;i++){
   double diff=lap(av,i)/C,t=gn*(av[i]-diff),f=1/sqrt(1+t*t);
   v[i]=s.u[i]-diff;B[i]=t*f;D[i]=gn*f*f*f;
   if(abs(eps*gn*s.u[i])>=1)abort();
  }
  for(int i=0;i<S;i+=5){
   double t=0;
   for(int l=i;l<i+5;l++){
    double den=0,z=0;
    for(auto &a:to[l])for(int h=0;h<2;h++){
     int j=a[h];double w=k*(h?.2:.8),r=v[l]-v[j];
     den+=w*r*r;z+=w*(B[l]+B[j])*r;
    }
    F[l]=z;t+=z+.5*D[l]*den;
   }
   double b=gn*(av[i]-lap(av,i)/C);
   for(int l=i;l<i+5;l++)src[l]=gam*t/5-pow(eps,4)*pow(b,5)/gn;
  }
  for(int i=0;i<S;i+=5){
   double avg=0;for(int l=i;l<i+5;l++)avg+=F[l];
   double f=src[i]-lap(src,i)/C-gam*avg/5;
   for(int l=i;l<i+5;l++)s.p[l]+=dt*(n?.5+.5:.5)*gn*gn/(eps*eps)*(-lap(s.u,l)+gam*F[l]+f);
  }
  for(int i=0;i<S;i++)s.u[i]+=dt*s.p[i]/(gn*gn1);
 }
};
Z measure(const State&s){
 Z z{};for(int i=0;i<S;i++)z+=s.u[i]*polar(2./S,-tau*(i/5%5)/5);return z;
}
int main(){
 static Graph a(0),b(1);
 long ca=long(S)*a.count(0,0,10),cb=long(S)*b.count(0,0,10);
 cout<<setprecision(17)<<ca<<" "<<cb<<endl;
 double W[8];for(double &v:W)cin>>v;
 for(int test=-3;test<25;test++){
  State l{};
  int A=max(0,test)/5,B=max(0,test)%5,C=(A+2*B)%5,D=(A+3*B)%5;
  for(int i=0;i<S;i++){
   int x=i/500%5,y=i/25%5,w=i/5%10,z=i%5;
   double data[4]={double(x==A&&y==0)*cos(tau*z/5),double(y==B)*cos(tau*(z+w)/5),double(x==C&&y==0)*cos(tau*2*z/5+.34),double(y==3*D%5)*cos(tau*(2*z+w)/5+.521)};
   if(test>=-1)for(int j=0;j<4;j++){l.u[i]+=.1*data[j]*W[2*j];l.p[i]+=.1*data[j]*W[2*j+1];}
   if(test==-3){int q=no(x,y,w%5,z);l.u[i]=.2*sin(q*q*.4527);l.p[i]=.15*cos(q*3.141);}
   if(test==-2||test==-1)l.u[i]+=(test==-2?1.:1e-4)*cos(tau*(i/500)/20);
  }
  State r=l;double worst=0;
  int nt=test==-3?160:test<0?1:797;
  for(int n=0;n<nt;n++){
   double gam=test==-2?0:.032;
   a.advance(l,n,gam);b.advance(r,n,gam);
   for(int i=0;i<S;i++)worst=max(worst,max(abs(l.u[i]-r.u[i]),abs(l.p[i]-r.p[i])));
  }
  Z m=measure(l);
  cout<<test<<" "<<worst<<" "<<r.u[0]-l.u[0]<<" "<<abs(measure(r)-m)<<" "<<real(m)<<" "<<imag(m)<<endl;
 }
}
