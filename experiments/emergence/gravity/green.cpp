#include <cmath>
#include <iostream>
#include <vector>
#include <iomanip>
#include <string>
#include <algorithm>
using namespace std;
const double tau=2*acos(-1.);
int main(int argc,char **argv){
  if(argc!=6)return 1;
  int L=stoi(argv[1]),Y=stoi(argv[2]),Z=stoi(argv[3]),T=stoi(argv[4]);
  string group=argv[5];bool H=group=="H";
  if(Z%Y||L<32)return 2;
  int d=H?4:6,size=2*L+1;
  vector<double> c(Z),diag(size),ratio(size),G(33),r(T+1),old(size+2),next(size+2),axis(33);
  for(int i=0;i<Z;++i)c[i]=2*cos(tau*i/Z);
  // Dirichlet x boundary, cyclic Fourier in y,z. Simultaneous sign flip is redundant.
  for(int j=0;j<=Z/2;++j)for(int u=0;u<Y;++u){
    double wt=(j==0||j==Z/2?1.:2.)/(double(Y)*Z);
    int base=u*(Z/Y);
    for(int x=-L;x<=L;++x){
      int p=((base+x*j)%Z+Z)%Z;
      diag[L+x]=H?d-c[p]:d-c[base]-c[j];
    }
    // Eliminate from either boundary towards source.
    double b=0,a=0;
    for(int x=0;x<L;++x){
      a=1/(diag[x]-a);
      b=ratio[2*L-x]=1/(diag[2*L-x]-b);
    }
    double q=d/(diag[L]-a-b);
    G[0]+=wt*q;
    for(int x=1;x<=32;++x){q*=ratio[L+x];G[x]+=wt*q;}
    if(T){
      fill(old.begin(),old.end(),0);old[L+1]=1;
      for(int t=0;t<=T;++t){
        r[t]+=wt*old[L+1];
        for(int x=0;x<=32;++x)axis[x]+=wt*old[L+1+x];
        for(int x=1;x<=size;++x)next[x]=(old[x-1]+old[x+1]+(d-diag[x-1])*old[x])/d;
        old.swap(next);
      }
    }
  }
  cout<<setprecision(15);
  for(int x=0;x<=32;++x)cout<<"G,"<<x<<','<<G[x]<<','<<axis[x]<<'\n';
  for(int t=0;t<=T;++t)if(T)cout<<"P,"<<t<<','<<r[t]<<",0\n";
}
