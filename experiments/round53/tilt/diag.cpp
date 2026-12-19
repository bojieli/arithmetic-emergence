// Standard C++17, realification of 5 by 5 Hermitian matrices.
#include <cmath>
#include <iostream>
#include <iomanip>
#include <complex>
#include <algorithm>
using namespace std;
using C=complex<double>;
constexpr int p=5,N=10;
const double B=2*acos(-1.)/5;
int main(){
  double x,y,k;int r;
  cout<<setprecision(17);
  while(cin>>x>>y>>k>>r){
    C M[p][p]{};
    auto edge=[&](int a,int b,double w){
      for(int i=0;i<p;i++){
        int j=(i+a+p)%p;
        C z=polar(w,x*a+y*b+B*r*b*j);
        M[i][i]+=2*w;
        M[i][j]-=z;M[j][i]-=conj(z);
      }
    };
    edge(2,1,1);edge(-1,2,1);edge(1,0,k);edge(0,1,k);
    double A[N][N]{},Q[N][N]{};
    for(int i=0;i<p;i++)for(int j=0;j<p;j++){
      A[i][j]=A[i+p][j+p]=real(M[i][j]);
      A[i+p][j]=imag(M[i][j]);A[i][j+p]=-imag(M[i][j]);
    }
    for(int i=0;i<N;i++)Q[i][i]=1.;
    for(int sweeps=0;sweeps<40;sweeps++){
      double off=0;
      for(int a=0;a<N;a++)for(int b=a+1;b<N;b++){
        double h=A[a][b];
        off=max(off,abs(h));if(abs(h)<2e-16)continue;
        double tau=(A[b][b]-A[a][a])/(2*h),t=copysign(1.,tau)/(abs(tau)+hypot(1.,tau));
        double c=1/hypot(1.,t),s=c*t;
        A[a][a]-=t*h;A[b][b]+=t*h;A[a][b]=A[b][a]=0;
        for(int j=0;j<N;j++){
          if(j!=a && j!=b){
            double f=A[j][a],g=A[j][b];
            A[j][a]=A[a][j]=c*f-s*g;
            A[j][b]=A[b][j]=s*f+c*g;
          }
          double f=Q[j][a],g=Q[j][b];Q[j][a]=c*f-s*g;Q[j][b]=s*f+c*g;
        }
      }
      if(off<2e-15)break;
    }
    int idx[N];for(int j=0;j<N;j++)idx[j]=j;
    sort(idx,idx+N,[&](int i,int j){return A[i][i]<A[j][j];});
    for(int j=0;j<N;j+=2){
      if(abs(A[idx[j]][idx[j]]-A[idx[j+1]][idx[j+1]])>1e-11)return 2;
      cout<<A[idx[j]][idx[j]]<<" ";
    }
    for(int j=0;j<N;j++)cout<<Q[j][idx[0]]<<" ";
    cout<<endl;
  }
}
