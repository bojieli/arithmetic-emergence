#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <array>
using namespace std;
constexpr double h=2./3,dt=.05;
constexpr int N=7200,M=N+8,B=5*M;
template<int P>
void run(int K,double alpha,double stretch){
 constexpr int L=2*(P-1),Q=L+1;
 double H[P][Q],G[P][Q],nodes[Q],probe[P];
 assert(fread(H,sizeof(double),P*Q,stdin)==P*Q);
 assert(fread(G,sizeof(double),P*Q,stdin)==P*Q);
 assert(fread(nodes,sizeof(double),Q,stdin)==Q);
 assert(fread(probe,sizeof(double),P,stdin)==P);
 vector<double> a(B*P),b(B*P),force(B*P),u(M),inv(M),ang(M*P);
 double m=sqrt((2-2*cos(2*K*M_PI/5))/8);
 for(int i=1;i<M;i++){
  inv[i]=1/(h*i);
  for(int l=0;l<P;l++)ang[l*M+i]=2*l*(2*l+1)*inv[i]*inv[i];
 }
 for(int k=0;k<5;k++){
  double theta=2*K*M_PI*k/5+(K==2?M_PI/7:0.);
  for(int i=1;i<N-1;i++){
   double r=h*i;
   for(int l=0;l<P;l++){
    double I=0.;
    for(int j=0;j<Q;j++)I+=G[l][j]*exp(-.5*r*r/4900*(1+nodes[j]*nodes[j]*(1/(stretch*stretch)-1)));
    double v=.009208151015845567*alpha*r*I;
    a[l*B+k*M+i]=v*cos(theta);b[l*B+k*M+i]=v*m*sin(theta);
   }
  }
 }
 for(int t=0;t<=8000*20;t++){
  if(t%20==0){
   double y[5]={};
   for(int k=0;k<5;k++)for(int l=0;l<P;l++)y[k]+=probe[l]*a[l*B+k*M+15]/10.;
   fwrite(y,8,5,stdout);
   if(t==200*20||t==320*20||t==480*20)for(int l=0;l<P;l++)for(int k=0;k<5;k++)fwrite(a.data()+l*B+k*M,8,210,stderr);
  }
  if(t==8000*20)break;
  // Block the radius to keep projected force and five components in cache.
  constexpr int C=96;
  for(int start=1;start<N-1;start+=C){
   int n=min(C,N-1-start);
   for(int j=0;j<Q;j++){
    double w[5][C],v[5][C];
    for(int k=0;k<5;k++)for(int i=0;i<n;i++){
     double z=0.;
     for(int l=0;l<P;l++)z+=a[l*B+k*M+start+i]*H[l][j];
     v[k][i]=z*inv[start+i];
     w[k][i]=z*(2+v[k][i]);
    }
    for(int k=0;k<5;k++)for(int i=0;i<n;i++){
     double f=(1+v[k][i])*(2*w[k][i]-w[(k+1)%5][i]-w[(k+4)%5][i])*(1./16);
     for(int l=0;l<P;l++){
      auto &x=force[l*B+k*M+start+i];
      x=(j==0?0.:x)+G[l][j]*f;
     }
    }
   }
   for(int l=0;l<P;l++)for(int k=0;k<5;k++){
    auto x=&a[l*B+k*M],y=&b[l*B+k*M],F=&force[l*B+k*M];
    for(int i=start;i<start+n;i++){
     double acc=(16*(x[i-1]+x[i+1])-30*x[i]-(i==1?-x[1]:x[i-2])-x[i+2])/(12*h*h)-ang[l*M+i]*x[i]-F[i];
     y[i]=t?2*x[i]-y[i]+dt*dt*acc:x[i]+dt*(y[i]+.5*dt*acc);
    }
   }
  }
  a.swap(b);
 }
}
int main(int argc,char**argv){
 int P=atoi(argv[1]),K=atoi(argv[2]);double f=atof(argv[3]),s=atof(argv[4]);
 if(P==2)run<2>(K,f,s);else if(P==3)run<3>(K,f,s);else if(P==4)run<4>(K,f,s);else if(P==5)run<5>(K,f,s);else if(P==6)run<6>(K,f,s);else if(P==7)run<7>(K,f,s);else if(P==9)run<9>(K,f,s);else if(P==11)run<11>(K,f,s);else return 1;
}
