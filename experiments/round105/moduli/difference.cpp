#include <cmath>
#include <iostream>
#include <algorithm>
#include <vector>
#include <array>
using namespace std;
int mod(int n,int p){int r=n%p;return r<0?r+p:r;}
int main(){
 const double tau=2*acos(-1.);
 int p,a,b,q,mask,B,origin;
 double alpha,beta;
 while(cin>>p>>a>>b>>q>>mask>>B>>alpha>>beta>>origin){
  int m=3*p-1,g=5*p-2,L=12*g,N=L*p,X=10*p,Y=5*p;
  int s=1;while((2*s)%p!=b)s++;
  array<int,3> cols={a,4*p,7*p},labels={m,m+2*p*g,m-2*p*g};
  vector<double> u(X*Y*N),v(u.size());
  auto idx=[=](int x,int y,int z){return ((x*Y+y)*p+mod(z,p))*L;};
  auto dist=[](int x,int y,int P){return min(abs(x-y),P-abs(x-y));};
  for(int z=0;z<p;z++)for(int w=0;w<L;w++){
   for(int i=0;i<3;i++)if(mask&(1<<i))
    u[idx(cols[i],0,z)+w]=.25*cos(tau*mod(labels[i]*w+L*z,N)/N+alpha);
   if(B){
    double val=.25*cos(tau*mod(g*w+2*L*z,N)/N+beta);
    for(int x=0;x<X;x++)u[idx(x,2*s,z)+w]=val;
   }
  }
  vector<int> U(N),V(N),UV(N);
  int k=(g-1)/2;
  for(int z=0;z<p;z++)for(int w=0;w<L;w++){
   auto shift=[&](int a,int b){
    int l=w+a;
    return L*mod(z+b+(l/L)*m,p)+l%L;
   };
   U[L*z+w]=shift(L/2,-m/2);
   V[L*z+w]=shift(k*L/g,-k*((p+1)/2));
   UV[L*z+w]=shift(L/2+k*L/g,-m/2-k*((p+1)/2));
  }
  int end=(mask&&B?s:p)+1;
  for(int t=0;t<=end;t++){
   vector<double> profile(L),rounding(L);
   for(int x=0;x<X;x++)for(int y=0;y<Y;y++){
    int dd=B?dist(y,2*s,Y):X+Y;
    for(int i=0;i<3;i++)if(mask&(1<<i))dd=min(dd,dist(x,cols[i],X)+dist(y,0,Y));
    if(dd>t+(t<end))continue;
    for(int z=0;z<p;z++){
     int h=idx(x,y,z),lf=idx((x+X-1)%X,y,z),rt=idx((x+1)%X,y,z);
     int dn=idx(x,(y+Y-1)%Y,z-q*x),up=idx(x,(y+1)%Y,z+q*x);
     if(dd<=t)for(int w=0;w<L;w++){
      int i=z*L+w,off=h-z*L;
      double w0=u[h+w],w1=u[off+U[i]],w2=u[off+V[i]],w3=u[off+UV[i]];
      if((w0==w1&&w2==w3)||(w0==w2&&w1==w3))continue;
      profile[w]+=(w0-w1)-(w2-w3);
      auto R=[](double t){return nearbyint(ldexp(t,44));};
      rounding[w]+=(R(w0)-R(w1))-(R(w2)-R(w3));
     }
     if(t==end)continue;
     for(int w=0;w<L;w++){
      double r=u[h+w];
      int wp=w+1==L?idx(x,y,z+m):h+w+1;
      int wm=w==0?idx(x,y,z-m)+L-1:h+w-1;
      double nn=u[lf+w]+u[rt+w]+u[dn+w]+u[up+w]+u[wp]+u[wm];
      v[h+w]=1.72*r-v[h+w]+.04*nn+(r==0?0:.004*r*log(max(r*r,1.e-100)));
     }
    }
   }
   for(int w=0;w<L;w++){profile[w]/=p;rounding[w]=ldexp(rounding[w],-44)/p;}
   cout.write((const char*)profile.data(),sizeof(double)*L);
   cout.write((const char*)rounding.data(),sizeof(double)*L);
   u.swap(v);
  }
 }
}

