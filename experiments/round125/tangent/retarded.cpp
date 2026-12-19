#include <complex>
#include <vector>
#include <iostream>
#include <iomanip>
#include <cmath>
#include <algorithm>
using namespace std;
using Z=complex<double>;
struct Pair {Z a,h;};
int main(){
 int radius,taper;
 double width,K,ar,ai,cell[5],fp[4],e[4];
 if(!(cin>>radius>>taper>>width>>K>>ar>>ai))return 1;
 for(double& x:cell)cin>>x;
 for(double& x:fp)cin>>x;
 for(double& x:e)cin>>x;
 int d,count;
 double beta;
 cin>>d>>beta>>count;
 const double c=sqrt(.04*(25+K));
 const int n=2*radius+11,step=n*n;
 vector<Pair> old(step*n),now(step*n);
 auto idx=[=](int x,int y,int w){return x+n*y+step*w+(radius+5)*(1+n+step);};
 Z re(ar,ai);
 vector<Z> phases(n);
 for(int x=-radius;x<=radius;x++)phases[x+radius]=polar(1.,4*M_PI*((x+1000)%5)/5);
 for(int w=-radius;w<=radius;w++)for(int y=-radius;y<=radius;y++)for(int x=-radius;x<=radius;x++){
  int i=idx(x,y,w);
  double r=.2*sqrt(double(x*x+y*y+w*w))/width;
  double f=exp(-.5*r*r)*cell[(x+1000)%5];
  if(taper&&r>2.5)f*=r>=3?0.:.5+.5*cos(2*M_PI*(r-2.5));
  now[i].a=f;
  old[i].a=re*f;
 }
 double phase=0,slope=0,centroid=0;
 vector<double> B(n*n*n);
 for(int t=0;t<40;t++){
  double T=64+.2*t,dr=10./count;
  vector<double> grid(120*count/10+1);
  for(size_t j=1;j<grid.size();j++){
   double r=j*dr,u=0;
   for(int k=0;k<count;k++){
    double tau=T*(k+.5)/count,h=hypot(7.5,beta*tau/7.5);
    double a=(r-c*(T-tau))/h,b=(r+c*(T-tau))/h;
    u+=(exp(-a*a)-exp(-b*b))/h;
   }
   grid[j]=c*d*T*u/(sqrt(M_PI)*r*count);
  }
  vector<double> shell(360000);
  for(int j=0;j<int(shell.size());j++){
   double z=.2*sqrt(double(j))/dr;
   int k=int(z);double f=z-k;
   shell[j]=grid[k]+(grid[k+1]-grid[k])*f;
  }
  for(int w=-radius-5;w<=radius+5;w++)for(int y=-radius-5;y<=radius+5;y++)for(int x=-radius-5;x<=radius+5;x++)
   B[idx(x,y,w)]=shell[x*x+y*y+(5*d+w)*(5*d+w)];

  for(int w=-radius;w<=radius;w++)for(int y=-radius;y<=radius;y++)for(int x=-radius;x<=radius;x++){
   int i=idx(x,y,w);
   const Pair *v=&now[i];
   auto L=[&](Z Pair::*m){
    Z u=phases[x+radius];
    return 6*(1+K)*(v[0].*m)-K*((v[-1].*m)+(v[1].*m)+(v[-step].*m)+(v[step].*m)+u*(v[n].*m)+conj(u)*(v[-n].*m))
      -((v[-5].*m)+(v[5].*m)+(v[-5*step].*m)+(v[5*step].*m)+(v[-5*n].*m)+(v[5*n].*m));
   };
   Z a=L(&Pair::a),h=L(&Pair::h);
   auto delta=[&](int k,Z phase=Z(1.,0.)){return (B[i]-B[i+k])*phase*v[k].a;};
   Z u=phases[x+radius];
   Z m=2*B[i]*a+K*(delta(1)+delta(-1)+delta(n,u)+delta(-n,conj(u))+delta(step)+delta(-step))
      +delta(5)+delta(-5)+delta(5*n)+delta(-5*n)+delta(5*step)+delta(-5*step);
   old[i].a=2.*v[0].a-old[i].a+.04*(fp[t%4]*v[0].a-a);
   old[i].h=2.*v[0].h-old[i].h+.04*(fp[t%4]*v[0].h-h+e[t%4]*m);
  }
  now.swap(old);
  if(t<32)continue;
  Pair sum[3]={};
  double M=0,D=0,N=0,R=0;
  for(int w=-75;w<=75;w++)for(int y=-75;y<=75;y++)for(int x=-75;x<=75;x++){
   int r2=x*x+y*y+w*w;
   if(r2>75*75)continue;
   auto v=now[idx(x,y,w)];
   double dm=2*real(conj(v.a)*v.h);
   N+=norm(v.a);D+=dm;M+=.2*w*norm(v.a);R+=.2*w*dm;
   for(int z=0;z<3;z++){
    int q=w-10*(z-1);
    if(x*x+y*y+q*q<=25){
     sum[z].a+=cell[(x+1000)%5]*v.a;
     sum[z].h+=cell[(x+1000)%5]*v.h;
    }
   }
  }
  auto lag=[&](int k){return -imag(sum[k].h/sum[k].a);};
  phase+=lag(1)/8;slope+=d*(lag(2)-lag(0))/32;centroid+=d*(R/N-M*D/(N*N))/8;
 }
 cout<<setprecision(17)<<phase<<" "<<slope<<" "<<centroid<<endl;
}
