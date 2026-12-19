#include <vector>
#include <complex>
#include <iostream>
#include <iomanip>
#include <cmath>
#include <algorithm>
using namespace std;
using Z=complex<double>;
const double pi=acos(-1.);
void inverse(vector<Z>& v){
 int n=v.size();
 for(int j=0,i=1;i<n;i++){
  int b=n>>1;for(;j&b;b>>=1)j^=b;
  j^=b;if(i<j)swap(v[i],v[j]);
 }
 for(int len=2;len<=n;len*=2){
  for(int j=0;j<len/2;j++){
   Z f=polar(1.,2*pi*j/len);
   for(int i=j;i<n;i+=len){
    Z u=v[i],w=f*v[i+len/2];
    v[i]=u+w;v[i+len/2]=u-w;
   }
  }
 }
 for(Z& a:v)a/=n;
}
void sample(int R,int n,double t,int type){
 vector<Z> a(n);
 double v2=0;
 // Type 0 partial series; 1 Fejer; 2 spectral logarithm sampled on finite ring.
 if(type!=2){
   for(int r=1;r<=R;r++){
    double w=type==0?1.:1.-r/(R+1.);
    double c=(r%2?1:-1)*w/r;
    a[r]=Z(0,-n*c);a[n-r]=conj(a[r]);v2+=2*w*w;
   }
   inverse(a);
 }else for(int i=0;i<n;i++)a[i]=2*pi*(i<n/2?i:i-n)/n;
 double emax=0;
 for(Z& x:a){emax=max(emax,abs(x.real()));x=polar(1.,-t*x.real());}
 inverse(a);
 double sum=0,mean=0,second=0,neg=0,negx=0,far=0,mpos=0;int target=lround(t);
 for(int i=0;i<n;i++){
   int x=(i<n/2?i:i-n);
   double p=norm(a[i]);sum+=p;mean+=x*p;second+=double(x)*x*p;
   if(x<0){neg+=p;negx+=x*p;}else mpos+=x*p;
   if(abs(x)>n/3)far+=p;
 }
 cout<<type<<','<<R<<','<<n<<','<<t<<','<<target<<','<<norm(a[target])<<','<<sum<<','<<mean<<','<<second<<','<<t*t*v2<<','<<neg<<','<<negx<<','<<mpos<<','<<far<<','<<emax<<'\n';
}
int main(){
 cout<<setprecision(15)<<"type,R,N,t,target,fidelity,mass,mean,second,predicted_second,negative_mass,negative_first,positive_first,wrap_tail,max_energy\n";
 for(int n:{32768,65536}){
  for(int mode:{0,1})for(int r:{1,2,4,8,16,32,64,128,256,512})for(double t:{1.,2.})sample(r,n,t,mode);
  for(double t:{1.,1.01,1.1,1.25,1.5,2.})sample(0,n,t,2);
 }
}
