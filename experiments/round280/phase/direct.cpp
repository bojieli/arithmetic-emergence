#include <vector>
#include <iostream>
#include <iomanip>
#include <array>
#include <cmath>
#include <algorithm>
using namespace std;
using Grid=vector<double>;
constexpr double K0=.20890894205034952,W=1+K0,C=12*W;
struct Job{int n,law,T,L; double gamma,eta,zr,zi;};
double fp[4];
array<double,19> run(Job d){
 int n=d.n,N=5*d.L*n,stop=5*n*d.T,hop=d.law?4:5;
 double k=K0/(n*n),w=W-k,h=d.law?.8*k:k,H=d.law?.2*k:w;
 double f=1./(double(n)*n*n*n);
 Grid a(N),b(N),u(N),v(N),s(N),l(N),x(N),y(N),r(N),t(N);
 vector<int> prev(N),next(N),left(N),right(N),L(N),R(N);
 for(int j=0;j<N;j++){
  prev[j]=(j+N-1)%N;next[j]=(j+1)%N;left[j]=(j+N-5)%N;right[j]=(j+5)%N;
  L[j]=(j+N-hop)%N;R[j]=(j+hop)%N;
  double z=2*M_PI*j/N;
  x[j]=cos(z);y[j]=-sin(z);r[j]=cos(2*z);t[j]=-sin(2*z);
  a[j]=d.eta*x[j];b[j]=d.eta*(d.zr*x[j]+d.zi*y[j]);
 }
 auto lap=[&](const Grid&o,int j){
  return k*(2*o[j]-o[prev[j]]-o[next[j]])+w*(2*o[j]-o[left[j]]-o[right[j]]);
 };
 array<double,19> out{};
 for(int q=0;q<stop;q++){
  for(int j=0;j<N;j++){
   l[j]=lap(a,j);u[j]=a[j]-l[j]/C;v[j]=u[j]/sqrt(1+u[j]*u[j]);
  }
  for(int j=0;j<N;j++){
   double db=.5*(1-v[j]*v[j])*sqrt(1-v[j]*v[j]);
   auto term=[&](int i){double z=u[j]-u[i];return z*(v[j]+v[i]+db*z);};
   double p=u[j]*u[j];
   s[j]=d.gamma*(h*(term(prev[j])+term(next[j]))+H*(term(L[j])+term(R[j])))-f*p*p*u[j];
  }
  for(int j=0;j<N;j++){
   double z=2*a[j]-b[j]+.04*(fp[q%4]*a[j]-l[j]+s[j]-lap(s,j)/C);
   if(!(abs(z)<1.)){out[0]=2.;return out;}
   out[0]=max(out[0],abs(z));b[j]=z;
  }
  swap(a,b);
  if(q+1==stop/2||q+1==stop){
   int i=q+1==stop?10:1;
   for(int j=0;j<N;j++){
    out[i]+=a[j]/N;
    for(int z=0;z<2;z++){
     double val=2*(z?b[j]:a[j])/N;
     int m=i+1+4*z;
     out[m]+=x[j]*val;out[m+1]+=y[j]*val;out[m+2]+=r[j]*val;out[m+3]+=t[j]*val;
    }
   }
  }
 }
 return out;
}
int main(){
 for(double &u:fp)cin>>u;
 int n;cin>>n;vector<Job> jobs(n);vector<array<double,19>> out(n);
 for(auto&j:jobs)cin>>j.n>>j.law>>j.T>>j.L>>j.gamma>>j.eta>>j.zr>>j.zi;
 #pragma omp parallel for schedule(dynamic)
 for(int i=n-1;i>=0;i--)out[i]=run(jobs[i]);
 cout<<setprecision(17);
 for(auto&v:out){for(double x:v)cout<<x<<" ";cout<<"\n";}
}
