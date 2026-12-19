#include <iostream>
#include <iomanip>
#include <vector>
#include <cmath>
#include <complex>
#include <algorithm>
using namespace std;
using Z=complex<double>;
const double pi=acos(-1.),K=.20890894205034952,eta=1+.04*(.2*log(84.79318771573914)-.8),m=2+eta+1/eta;
double H(double y){
 double u=.04*y*(1+y*(-.0033339821809092386+y*(4.406626198788042e-6-y*.00004)));
 return u*(m-2-u)*(2*m-(m+2)*u+u*u);
}
double Y(double p){
 double t=2-2*cos(5*p);
 double q[]={-231,2016,-9240,73920,13860,-2464,264};
 double a=0;for(int j=-3;j<=3;j++)a+=q[j+3]*2*(1-cos((1-5*j)*p))/78125;
 return (1+K)*t*(1+t*(1./12+t/90))+K*a;
}
void fft(vector<Z>& v,bool inv){
 int n=v.size();
 for(int i=1,j=0;i<n;i++){
  int k=n>>1;while(j&k){j^=k;k>>=1;}j|=k;
  if(i<j)swap(v[i],v[j]);
 }
 vector<Z> u(n/2);
 for(int i=0;i<n/2;i++)u[i]=polar(1.,(inv?2:-2)*pi*i/n);
 for(int w=2;w<=n;w*=2)
  for(int j=0;j<n;j+=w)
   for(int k=0;k<w/2;k++){
    Z a=v[j+k],b=u[k*(n/w)]*v[j+k+w/2];
    v[j+k]=a+b;v[j+k+w/2]=a-b;
   }
 if(inv)for(auto& x:v)x/=n;
}
void run(int D,int N){
 vector<Z> v(N),dip(N),p(N);
 for(int j=0;j<=N;j++){
  double a=pi*j/N,t=Y(a)*3/D*N/32,w=(j==0||j==N?.5:1.)/N;
  int i=int(t);
  for(int s=i;s<=i+1;s++){
   double b=w*(1-abs(s-t));v[s]+=b;dip[s]+=b*(1-cos(a));
  }
 }
 fft(v,false);fft(dip,false);
 for(int k=0;k<2;k++){
  for(int i=0;i<N;i++){
   Z b=k?dip[i]:v[i];for(int j=1;j<D;j++)b*=v[i];p[i]=b;
  }
  fft(p,true);
  double a=H(.125),tot=0,mu=0,mu2=0,low=0,neg=0,at[48]={};
  for(int i=0;i<int(24.4*N/32);i++){
   double w=p[i].real(),s=H(i*32./N);
   tot+=w;mu+=w*s;mu2+=w*s*s;neg+=min(0.,w);
   if(i<N/256){low+=w;continue;}
   if(i==N/256){low+=w/2;w/=2;}
   double b=w/s;for(double& z:at){z+=b;b*=a/s;}
  }
  cout<<D<<" "<<k<<" "<<N<<" "<<tot<<" "<<mu<<" "<<mu2<<" "<<low<<" "<<neg;
  for(double u:at)cout<<" "<<u;cout<<endl;
 }
}
int main(){
 cout<<setprecision(16);
 for(int n:{131072,524288})for(int d=2;d<=5;d++)run(d,n);
}
