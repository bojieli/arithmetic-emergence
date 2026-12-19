#include <vector>
#include <array>
#include <cmath>
#include <cstdio>
#include <algorithm>
using namespace std;
using Field=vector<double>;
constexpr double K0=.20890894205034952,C=12*(1+K0),A=84.79318771573914,B=35.209983648649875;
constexpr double tau=2*3.14159265358979323846;
int mod(int x,int p){return (x%p+p)%p;}
struct Graph{
 int X,Y,P,W,V,q;
 vector<array<int,12>> adj;
 Field u,prev,m,S,v,b,J,r,U,M;
 Graph(int twist,bool big):X(big?50:5),Y(big?10:5),P(big?25:5),W(big?10:5),V(X*Y*P*W),q(twist),adj(V),u(V),prev(V),m(V),S(V),v(V),b(V),J(V),r(V),U(V),M(V){
  for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int n=0;n<W;n++)for(int z=0;z<P;z++){
   int i=idx(x,y,n,z),k=0;
   for(int h:{1,5})for(int d:{h,-h}){
    adj[i][k++]=idx(x+d,y,n,z);
    adj[i][k++]=idx(x,y+d,n,z+d*x*q);
    adj[i][k++]=idx(x,y,n+d,z);
   }
  }
 }
 int idx(int x,int y,int n,int z)const{return ((mod(x,X)*Y+mod(y,Y))*W+mod(n,W))*P+mod(z,P);}
 void avg(const Field&x,Field&out){
  for(int i=0;i<V;i+=P){
   double a=0;for(int j=i;j<i+P;j++)a+=x[j];
   for(int j=i;j<i+P;j++)out[j]=a/P;
  }
 }
 void run(int a,int c,int d,double g,int N,double coeff,int tmax,int check){
  double eps=1./d,k=K0*eps*eps,H=1+K0-k;
  double mu2=coeff*coeff*(k+25*H)/N/N;
  int degree=P==5?6:12;
  auto lap=[&](const Field&x,int i){
   double L=0;
   for(int j=0;j<degree;j++)L+=(j<6?k:H)*(x[i]-x[adj[i][j]]);
   return L;
  };
  for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int n=0;n<W;n++)for(int z=0;z<P;z++){
   int i=idx(x,y,n,z);
   double av=x%5==a&&y%5==0&&z%5==0;
   double bv=y%5==2&&c>=0?cos(tau*((c*z+n)%5)/5):0;
   if(check==2)av=cos(tau*((x+2*y+n)%5)/5); 
   if(check==3)av=cos(tau*((x+2*y+n+z)%5)/5);
   prev[i]=u[i]=.1*(av+bv);
  }
  double peak=0;
  for(int t=0;t<=tmax;t++){
   for(double x:u)peak=max(peak,abs(eps*x));
   if(check){
    fwrite(&peak,8,1,stdout);
    fwrite(u.data(),8,V,stdout);
   }else if(t==d||t==2*d||t==4*d||t==8*d){
    double profile[25]={};
    for(int i=0;i<V;i++)profile[5*(i/P/W/Y%5)+(i/P%W%5)]+=u[i]*25./V;
    fwrite(&peak,8,1,stdout);
    fwrite(profile,8,25,stdout);
   }
   if(t==tmax)break;
   avg(u,m);
   for(int i=0;i<V;i++){
    double l=lap(m,i)/C;
    S[i]=m[i]-l;v[i]=u[i]-l;b[i]=S[i]/sqrt(1+S[i]*S[i]);
   }
   for(int i=0;i<V;i++){
    double a=0,f=0;
    for(int j=0;j<degree;j++){
     int h=adj[i][j];
     double dx=v[i]-v[h],weight=j<6?k:H;
     f+=weight*(b[i]+b[h])*dx;
     a+=weight*dx*dx;
    }
    J[i]=f;r[i]=f+.5*a/pow(1+S[i]*S[i],1.5);
   }
   avg(J,U);avg(r,M);
   double fp=.2*log(t%4==0||t%4==3?A:B)-.8;
   for(int i=0;i<V;i++)prev[i]=2*u[i]-prev[i]+.04*(fp*u[i]-lap(u,i)-mu2*(S[i]-lap(S,i)/C)+g*(M[i]-lap(M,i)/C+J[i]-U[i]));
   u.swap(prev);
  }
 }
};
int main(){
 int big,q,rows;
 while(scanf("%d%d%d",&big,&q,&rows)==3){
  Graph h(q,big);
  for(int i=0;i<rows;i++){
   int a,b,d,N,t,check;double g,coeff;
   if(scanf("%d%d%d%lf%d%lf%d%d",&a,&b,&d,&g,&N,&coeff,&t,&check)!=8)return 1;
   h.run(a,b,d,g,N,coeff,t,check);
  }
 }
}
