#include <algorithm>
#include <cmath>
#include <complex>
#include <iostream>
#include <vector>
#include <fstream>
#include <iomanip>
#include <numeric>
#include <stdexcept>
using namespace std;
using Z=complex<double>;
using V=vector<Z>;
using M=vector<V>;
const double tau=2*acos(-1.);
Z cis(double x){return polar(1.,x);}
Z dot(const V&a,const V&b){Z s=0;for(int i=0;i<int(a.size());i++)s+=conj(a[i])*b[i];return s;}
Z unit(Z z){if(abs(z)<1e-12)throw runtime_error("zero overlap");return z/abs(z);}
double err=0,serr=0,overr=0;
struct Eigen{vector<double> e;V v;};
Eigen cell(int m,int r,double x,double y,bool seam=false){
 M H(m,V(m)),U(m,V(m));
 for(int i=0;i<m;i++){
  U[i][i]=1;
  H[i][i]=4-2*cos(y+tau*r*i/m);
  int j=(i+1)%m;
  H[i][j]=-cis(seam?(j==0?m*x:0.):x);H[j][i]=conj(H[i][j]);
 }
 auto A=H;
 for(int sweep=0;sweep<30;sweep++){
  bool done=true;
  for(int p=0;p<m;p++)for(int q=p+1;q<m;q++){
   double b=abs(A[p][q]);
   if(b<4e-16)continue;
   done=false;double z=(real(A[q][q])-real(A[p][p]))/(2*b);
   double t=copysign(1.,z)/(abs(z)+hypot(1.,z)),c=1/sqrt(1+t*t);Z s=A[p][q]*(c*t/b);
   A[p][p]-=b*t;A[q][q]+=b*t;A[p][q]=A[q][p]=0;
   for(int i=0;i<m;i++){
    if(i!=p&&i!=q){
     Z a=A[i][p],d=A[i][q];A[i][p]=c*a-conj(s)*d;A[i][q]=s*a+c*d;
     A[p][i]=conj(A[i][p]);A[q][i]=conj(A[i][q]);
    }
    Z a=U[i][p],d=U[i][q];U[i][p]=c*a-conj(s)*d;U[i][q]=s*a+c*d;
   }
  }
  if(done)break;
 }
 vector<double> E;V v;
 for(int i=0;i<m;i++)E.push_back(real(A[i][i]));
 int p=min_element(E.begin(),E.end())-E.begin();
 sort(E.begin(),E.end());
 for(int i=0;i<m;i++)v.push_back(U[i][p]);
 for(int i=0;i<m;i++){
  Z s=-E[0]*v[i];for(int j=0;j<m;j++)s+=H[i][j]*v[j];
  err=max(err,abs(s));
 }
 return {E,v};
}
int inv(int m,int r){for(int j=1;j<m;j++)if((j*r%m+m)%m==1)return j;return 0;}
