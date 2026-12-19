#include <vector>
#include <complex>
#include <array>
#include <cmath>
#include <algorithm>
#include <iostream>
#include <iomanip>
#include <cassert>
using namespace std;
using C=complex<double>;
using V=vector<double>;
constexpr int N=500, M=25*N;
const double tau=2*acos(-1.);
double potential(double u){return .1*log(max(1.e-100,u*u));}
double acc(double u){return (potential(u)-1.1)*u;}
double oscillator(double t){
 int n=1+int(abs(t)*256);double h=t/n;
 double x=1,y=0;
 for(int i=0;i<n;i++){
  double a=acc(x),b=acc(x+h*y/2),c=acc(x+h*y/2+h*h*a/4),d=acc(x+h*y+h*h*b/2);
  double dx=y+h*(a+b+c)/6;
  y+=h*(a+2*b+2*c+d)/6;
  x+=h*dx;
 }
 return x;
}
double position(int i){return .2*remainder(double(i),N);}
int cyc(int i){return (i+N)%N;}
int idx(int x,int z){return 5*((x+5)%5)+(z+5)%5;}
double gap(int i,double center){return remainder(position(i)-center,N*.2);}
struct Background{
 V now,previous,center;
 Background(double v):center(603){
  double g=1/sqrt(1-v*v/1.01);
  V a(N),b(N),c(N);
  for(int i=0;i<N;i++){
   double x=position(i);
   auto init=[&](double t){return exp(-.05*pow(g*(x-v*t),2)/1.01)*oscillator(g*(t-v*x/1.01));};
   a[i]=init(0);b[i]=init(-.2);
  }
  for(int t=-300;t<=602;t++){
   if(!t){now=a;previous=b;}
   C centroid=0;
   for(int i=0;i<N;i++){
    double U=a[i];
    double slope=a[cyc(i+1)]-U,D=a[cyc(i+5)]-U;
    c[i]=2*U-b[i]+.04*((potential(U)-1.)*U+.25*(slope+a[cyc(i-1)]-U)+D+a[cyc(i-5)]-U);
    double p=(c[i]-b[i])/.4;
    centroid+=(p*p+.25*slope*slope+D*D+U*U*(1.1-potential(U)))*polar(1.,tau*i/N);
   }
   if(t>=0)center[t]=arg(centroid)*(.2*N/tau);
   b.swap(a);a.swap(c);
  }
 }
};
int main(int argc,char**argv){
 int mode=atoi(argv[1]),a=atoi(argv[2]);
 Background bg(mode==3?0.:.35);
 cout<<setprecision(16);
 double C5[5];C root[5];
 for(int i=0;i<5;i++){C5[i]=cos(tau*i/5);root[i]=polar(.2,-tau*i/5);}
 for(int b=0;b<5;b++){
  V u(5*M),p(5*M),mask(N);
  array<array<int,4>,25> st;
  for(int j=0;j<5;j++)for(int w=0;w<N;w++){
   double r=gap(w,bg.center[0]);
   mask[w]=abs(r)<=4?.01*exp(-.05*r*r):0.;
   for(int x=0;x<5;x++)for(int z=0;z<5;z++){
    int i=j*M+25*w+idx(x,z),d=(mode==2?0:x)-b;
    st[idx(x,z)]={idx(x+1,z),idx(x-1,z),idx(x,z+d),idx(x,z-d)};
    p[i]=mode==1?0.:bg.previous[w];
    u[i]=(mode==1?0.:bg.now[w])+mask[w]*C5[z];
   }
  }
  for(int t=0;t<=602;t++){
   if(t==2)for(int j=0;j<5;j++)for(int w=0;w<N;w++)for(int x=0;x<5;x++)for(int z=0;z<5;z++)
    u[j*M+25*w+idx(x,z)]+=mask[w]*C5[(a*x+j)%5];
   if(t==3||t==182||t==242||t==302||t==482||t==542||t==602){
    double power=0,off=0;array<double,3> local{};array<C,3> sum{};
    for(int w=0;w<N;w++){
     C val=0.,odd=0.;
     for(int j=0;j<5;j++){
      double co=0,si=0;
      for(int x=0;x<5;x++)for(int z=0;z<5;z++){
       double d=u[j*M+25*w+idx(x,z)];
       co+=d*C5[z];si+=d*imag(root[z]);
      }
      val+=root[j]*co;odd+=root[j]*si;
     }
     power+=norm(val);off+=25*norm(odd);
     for(int k=0;k<3;k++)if(abs(gap(w,(1-k)*bg.center[t]+k*bg.center[0]))<=5){
       local[k]+=norm(val);sum[k]+=val;
     }
    }
    cout<<mode<<" "<<t-2<<" "<<a<<" "<<b<<" "<<bg.center[0]<<" "<<bg.center[t]<<" "<<power<<" "<<off;
    for(int k=0;k<3;k++)cout<<" "<<local[k]<<" "<<real(sum[k])<<" "<<imag(sum[k]);
    cout<<"\n";
   }
   if(t==602)break;
   for(int j=0;j<5;j++)for(int w=0;w<N;w++){
    const double *base=u.data()+j*M,*x=base+w*25;
    double *old=p.data()+j*M+w*25;
    int up=25*cyc(w+1),down=25*cyc(w-1),r=25*cyc(w+5),l=25*cyc(w-5);
    for(int i=0;i<25;i++){
     auto k=st[i];double c=x[i];
     double transverse=x[k[0]]+x[k[1]]+x[k[2]]+x[k[3]]-4*c;
     double axial=base[up+i]+base[down+i]-2*c,longitudinal=base[r+i]+base[l+i]-2*c;
     old[i]=2*c-old[i]+.04*(longitudinal+.25*(transverse+axial)+(potential(c)-1.)*c);
    }
   }
   p.swap(u);
  }
 }
}
