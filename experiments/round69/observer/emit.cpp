#include <vector>
#include <cmath>
#include <array>
#include <complex>
#include <iostream>
#include <iomanip>
using namespace std;
using C=complex<double>;
int main(int argc,char**argv){
 int p=atoi(argv[1]);
 for(int mode=0;mode<3;mode++){
  int s=p*p,n=s*s;
  double k=2*acos(-1.)/p;
  vector<double> co(s);
  for(int i=0;i<s;i++)co[i]=cos(k*i/p);
  auto id=[=](int x,int y,int z){return ((x+p)%p*s+(y+s)%s)*p+(z+p)%p;};
  vector<array<int,6>> neighbors(n);
  for(int x=0;x<p;x++)for(int y=0;y<s;y++)for(int z=0;z<p;z++){
   int g=x;
   neighbors[id(x,y,z)]={id(x+1,y,z),id(x-1,y,z),id(x,y+1,z+g),id(x,y-1,z-g),id(x,y+p,z),id(x,y-p,z)};
  }
  for(int a=0;a<(mode==2?1:p);a++)for(int b=0;b<(mode==1?1:p);b++){
   vector<double> u(n,1.),prev=u;
   for(int t=0;t<=62;t++){
    if((t==0&&mode!=1)||(t==2&&mode!=2))for(int x=0;x<p;x++)for(int y=0;y<s;y++)for(int z=0;z<p;z++){
     int phase=t==0?p*(z-b*y):p*a*x+y;
     double mask=1.;
     u[id(x,y,z)]+=.01*mask*co[(phase%s+s)%s];
    }
    if(t>=22){
      for(int z=0;z<p;z++)for(int x=0;x<p;x++)for(int l=0;l<p;l++){
       double value=u[id(x,l*p,z)];
       cout.write((char*)&value,sizeof(value));
      }
    }
    if(t==62)break;
    for(int i=0;i<n;i++){
     auto e=neighbors[i];double q=u[i];
     double d=u[e[0]]+u[e[1]]+u[e[2]]+u[e[3]]-4*q;
     double Y=u[e[4]]+u[e[5]]-2*q;
     prev[i]=2*q-prev[i]+.04*(.25*d+Y-q+.1*q*log(max(q*q,1e-100)));
    }
    u.swap(prev);
   }
  }
 }
}
