#include <vector>
#include <cmath>
#include <array>
#include <complex>
#include <iostream>
#include <iomanip>
using namespace std;
using C=complex<double>;
int main(){
 cout<<setprecision(17);
 for(int p:{3,5,7,9,11}) for(int mode=0;mode<(p==5?8:1);mode++){
  int s=p*p,n=s*s;
  double k=2*acos(-1.)/p;
  vector<double> co(s);
  for(int i=0;i<s;i++)co[i]=cos(k*i/p);
  auto id=[=](int x,int y,int z){return ((x+p)%p*s+(y+s)%s)*p+(z+p)%p;};
  vector<array<int,6>> neighbors(n);
  for(int x=0;x<p;x++)for(int y=0;y<s;y++)for(int z=0;z<p;z++){
   int g=mode==2?0:x;
   neighbors[id(x,y,z)]={id(x+1,y,z),id(x-1,y,z),id(x,y+1,z+g),id(x,y-1,z-g),id(x,y+p,z),id(x,y-p,z)};
  }
  for(int a=0;a<p;a++)for(int b=0;b<p;b++){
   vector<double> u(n,mode==1?0.:1.),prev=u;
   for(int t=0;t<=62;t++){
    if(t==0||t==2)for(int x=0;x<p;x++)for(int y=0;y<s;y++)for(int z=0;z<p;z++){
     int phase=t==0?p*(z-b*y):p*a*x+(mode==4?0:y)+(mode==5?p:0);
     double mask=mode==6?exp(-.5*pow(remainder(y*1.,s)/p,2)):1.;
     u[id(x,y,z)]+=.01*mask*co[(phase%s+s)%s];
    }
    if(t==2||t==3||t==4||t==7||t==12||t==22||t==42||t==62){
     C d=0.,offset=0.,missing=0.,pixel=0.;
     for(int l=0;l<p;l++){
      double r=0.,o=0.,one=0.;
      for(int x=0;x<p;x++)for(int z=0;z<p;z++){
       r+=u[id(x,l*p,z)]*co[p*z];
       o+=u[id(x,l*p+1,z)]*co[p*z];
       if(x==0)one+=u[id(x,l*p,z)]*co[p*z];
      }
      C c=polar(1./p,-k*l);
      d+=r*c;offset+=o*c;pixel+=one*c;
      if(l)missing+=r*c;
     }
     cout<<p<<' '<<mode<<' '<<t-2<<' '<<a<<' '<<b;
     for(C c:{d,offset,missing,pixel})cout<<' '<<real(c)<<' '<<imag(c);
     cout<<'\n';
    }
    if(t==62)break;
    for(int i=0;i<n;i++){
     auto e=neighbors[i];double q=u[i];
     double d=u[e[0]]+u[e[1]]+u[e[2]]+u[e[3]]-4*q;
     double Y=u[e[4]]+u[e[5]]-2*q;
     prev[i]=2*q-prev[i]+.04*(.25*d+(mode==7?0.:Y)-q+(mode==3?0.:.1*q*log(max(q*q,1e-100))));
    }
    u.swap(prev);
   }
  }
 }
}
