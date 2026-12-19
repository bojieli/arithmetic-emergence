#include <random>
#include <vector>
#include <cmath>
#include <cstdio>
#include <algorithm>
using namespace std;
int main(int argc,char**argv){
 int N=atoi(argv[1]),seed=atoi(argv[2]),n=N*N*N*5;double A=atof(argv[3]),dt=atof(argv[4]);
 vector<double> q(n),p(n),f(n),a(n);
 mt19937_64 r(seed);normal_distribution<double>d;double u=0,w=0;
 for(auto&v:q){v=d(r);u+=v;w+=v*v;}u/=n;w=sqrt(w/n-u*u);
 for(auto&v:q)v=A*(v-u)/w;
 double av=0;for(auto&v:p){v=d(r);av+=v/n;}for(auto&v:p)v=A*(v-av);
 double E0=0,e=0,err=0,mn=1,last=1,largest=-1e5;
 int J[]={1,4,6,9,11,14,16};double B[]={73920,13860,-9240,-2464,2016,264,-231};
 // Precompute directed offsets per x,y,z row. w is contiguous.
 int rows=N*N*5;
 vector<int> offs(rows*36);
 for(int b=0;b<rows;b++){
  int z=b%5,y=b/5%N,x=b/5/N,j=0;
  for(int h:{1,4,6,9,11,14,16,5,10})for(int s:{1,-1}){
   int l=h*s;
   offs[b*36+j++]=(((x+l+2*N)%N*N+y)*5+z)*N;
   offs[b*36+j++]=((x*N+(y+l+2*N)%N)*5+((z+l*x)%5+5)%5)*N;
  }
 }
 vector<double> pad(rows*(N+32));
 for(int it=0;it<10000;it++){
  for(int i=0;i<n;i++)f[i]=it?q[i]*(1+.5*q[i]):q[i];
  double bmean=0,K=0,H=0,L=0,vmean=0,amin=1,accmean=0;
  for(int b=0;b<rows;b++){
   int i=b*N;int*o=offs.data()+36*b;
   for(int j=0;j<N;j++){
    int k=i+j;double sum=0;
    for(int l=0;l<7;l++){
     int h=J[l];sum+=B[l]*(f[o[4*l]+j]+f[o[4*l+1]+j]+f[o[4*l+2]+j]+f[o[4*l+3]+j]+f[i+(j+h)%N]+f[i+(j+2*N-h)%N]);
    }
    double M=(6*f[k]-sum/78125)/8;
    auto T=[&](int l,int h){return 6*q[k]-q[o[l]+j]-q[o[l+1]+j]-q[o[l+2]+j]-q[o[l+3]+j]-q[i+(j+h)%N]-q[i+(j+N-h)%N];};
    double G=T(28,5)*(1./25+4./300)-T(32,10)/300;
    if(it==0){L+=q[k]*M;continue;}
    a[k]=-(1+q[k])*M-G;
    if(it>1)p[k]+=.5*dt*a[k];
    K+=p[k]*p[k];H+=f[k]*M+q[k]*G;
    bmean+=1+q[k];amin=min(amin,1+q[k]);accmean+=a[k];vmean+=p[k];
   }
  }
  if(!it){e=L/n;continue;}
  bmean/=n;mn=min(mn,amin);largest=max(largest,accmean/n);
  if(it==1)E0=K+H;err=max(err,abs((K+H)/E0-1));
  if(bmean<=.8||it==9999){
   double tc=dt*(it-2+(last-.8)/(last-bmean));
   printf("%d %d %g %g %.10g %.10g %.10g %.10g %.10g %.10g %.10g %.10g\n",N,seed,A,dt,e,tc,tc/sqrt(.4/e),mn,err,largest,vmean/n,bmean);break;
  }
  last=bmean;
  for(int i=0;i<n;i++){p[i]+=.5*dt*a[i];q[i]+=dt*p[i];}
 }
}
