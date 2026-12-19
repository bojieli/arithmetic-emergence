#include <cmath>
#include <vector>
#include <array>
#include <complex>
#include <iostream>
#include <algorithm>
using namespace std;
int mod(long long i,int n){int k=i%n;return k<0?k+n:k;}
int main(){
 int p,a,b,q,mask,B,origin;
 double alpha,beta;
 const double tau=2*acos(-1.);
 while(cin>>p>>a>>b>>q>>mask>>B>>alpha>>beta>>origin){
  int m=3*p-1,g=5*p-2,L=12*g,N=L*p,s=1;
  while(2*s%p!=b)s++;
  double cut=1e-50/(.25*pow(.04,s));
  auto G=[&](double x){return x*log(max(abs(x),cut));};
  array<int,3> cols={a,4*p,7*p},labels={m,m+2*p*g,m-2*p*g},bins={1,1+4*g,1-4*g};
  vector<double> A(N),D(N),LA(N),LD(N);
  for(int i=0;i<N;i++){
   A[i]=cos(tau*i/N+alpha);D[i]=cos(tau*i/N+beta);
   LA[i]=G(A[i]);LD[i]=G(D[i]);
  }
  array<complex<double>,9> results{};
  for(int w=0;w<L;w++){
   array<complex<double>,3> wt;
   for(int i=0;i<3;i++)wt[i]=polar(8./N,-tau*bins[i]*w/L);
   for(int j=0;j<3;j++){
    double sum=0;
    int lo=mod(1LL*labels[j]*(origin+w)-L*q*cols[j]*s,N);
    int hi=mod(1LL*g*(origin+w)+2*L*q*cols[j]*s,N);
    for(int z=0;z<p;z++){
     sum+=G(A[lo]+D[hi])-LA[lo]-LD[hi];
     lo+=L;if(lo>=N)lo-=N;hi+=2*L;if(hi>=N)hi-=N;
    }
    for(int i=0;i<3;i++)results[3*j+i]+=sum*wt[i];
   }
  }
  cout.write((const char*)results.data(),18*sizeof(double));
 }
}
