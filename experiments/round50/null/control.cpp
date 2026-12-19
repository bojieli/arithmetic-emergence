// Independent CPU implementation with real-space adjacency and complex fields.
#include <array>
#include <cmath>
#include <complex>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
using C=complex<double>;
const int L=40,N=5*L*L*L;
int id(int x,int y,int z,int w){return ((((x+L)%L)*L+(y+L)%L)*5+(z+L)%5)*L+(w+L)%L;}
int main(){
 cout.precision(17);
 vector<array<int,6>> graph(N);
 for(int x=0;x<L;x++)for(int y=0;y<L;y++)for(int z=0;z<5;z++)for(int w=0;w<L;w++){
 graph[id(x,y,z,w)]={id(x-1,y,z,w),id(x+1,y,z,w),id(x,y-1,z-x,w),id(x,y+1,z+x,w),id(x,y,z,w-1),id(x,y,z,w+1)};
 }
 for(int balanced:{0,1}){
   vector<double> u(N,.5),p=u;
   mt19937 gen(1);
   vector<int> ids(N);iota(ids.begin(),ids.end(),0);
   for(int i=0;i<N/10;i++){
     unsigned m=N-i,r=gen();while(r<(-m)%m)r=gen();
     swap(ids[i],ids[i+r%m]);u[ids[i]]+=balanced&&i%2?-.15:.15;
   }
   vector<array<C,3>> v(N),z(N),basis(N);
   for(int i=0;i<N;i++){
     int j=0;
     for(double k:{M_PI/10,2*M_PI/5,4*M_PI/5}){
       basis[i][j]=v[i][j]=polar(1.,k*(i%L));
       z[i][j]=v[i][j]*polar(1.,-2*asin(.1*sqrt(.8-.1*log(.25)+2-2*cos(k))));
       j++;
     }
   }
   double b=.5,a=.5;
   for(int t=0;t<=48;t++){
     double r=.8-.1*log(b*b);
     C sums[3]={},forces[3]={};
     for(int i=0;i<N;i++){
       double x=u[i],s=.8-.1*log(x*x),lap=0;
       for(int j:graph[i])lap+=u[j]-x;
       p[i]=2*x-p[i]+.04*(lap-x+.1*x*log(x*x));
       for(int k=0;k<3;k++){
         C l=0,w=v[i][k];
         for(int j:graph[i])l+=v[j][k]-w;
         sums[k]+=conj(basis[i][k])*w;
         forces[k]+=conj(basis[i][k])*w*(s-r);
         z[i][k]=2.*w-z[i][k]+.04*(l-s*w);
       }
     }
     for(int k=0;k<3;k++)cout<<balanced<<" "<<t<<" "<<k<<" "<<sums[k].real()/N<<" "<<sums[k].imag()/N<<" "<<forces[k].real()/N<<" "<<forces[k].imag()/N<<"\n";
     u.swap(p);v.swap(z);
     double y=2*b-a+.04*(-b+.1*b*log(b*b));a=b;b=y;
   }
 }
}
