#include <cmath>
#include <algorithm>
#include <vector>
#include <iostream>
#include <iomanip>
#include <cstdlib>
using namespace std;
const double pi=acos(-1.),al=.1;
double sq(double x){return x*x;}
struct Site {double f=0,p=0,a=0;};
int main(int argc,char** argv){
  int r=atoi(argv[1]),m=atoi(argv[2]);
  double g=atof(argv[3]),h=atof(argv[4]),L=atof(argv[5]);
  int n=lround(L/h),N=n+1;
  double C=1+sq(pi*r/6),Q=sqrt(C+3*al)*pow(pi/al,1.5);
  vector<Site> x(N*N);
  auto at=[&](int i,int j)->Site&{return x[i*N+j];};
  auto wt=[&](int i,int j){return 4*pi*h*h*h*i*(j?1.:.5);};
  for(int i=1;i<n;i++)for(int j=0;j<n;j++)
    at(i,j).f=pow(sqrt(al)*i*h,abs(m))*exp(-.5*al*h*h*(i*i+j*j));
  double S=0,U=0,mu=0,quad=0,w=0;
  auto moments=[&](){
    S=U=mu=quad=0;
    for(int i=1;i<n;i++)for(int j=0;j<n;j++){
      auto &c=at(i,j);
      double v=wt(i,j)*sq(c.f);
      S+=v;U+=v*c.p;mu+=.5*v*(m-i*h*c.a);
      quad+=v*(w-c.p)*h*h*(j*j-.5*i*i);
    }
    w=(Q+U)/S;
    auto boundary=[&](int i,int j){
      auto &c=at(i,j);double R=h*sqrt(i*i+j*j);
      c.p=g/(4*pi*R)*(Q+quad*(3*sq(j*h/R)-1)/(2*R*R));
      c.a=g*mu*i*h/(4*pi*R*R*R);
    };
    for(int i=0;i<=n;i++){boundary(i,n);boundary(n,i);}
  };
  double relax=h>.3?1.05:2/(1+.52*h),rp=2/(1+3./n),delta=0;
  int iter=0;
  for(iter=0;iter<30000;iter++){
    moments();
    delta=0;
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
      auto &c=at(i,j),&right=at(i+1,j),&left=at(max(i-1,0),j),&up=at(i,j+1),&down=at(i,abs(j-1));
      double R=i?1+.5/i:4.,B=i?1-.5/i:0,D=i?4:6;
      auto rhs=[&](double Site::*u){return R*(right.*u)+B*(left.*u)+up.*u+down.*u;};
      double gh=g*h*h*sq(c.f);
      double dp=rp*((rhs(&Site::p)+gh*w)/(D+gh)-c.p);
      c.p+=dp;
      delta=max(delta,abs(dp));
      if(!i) continue;
      double da=rp*((rhs(&Site::a)+gh*m/(i*h))/(D+gh+1./(i*i))-c.a);
      c.a+=da;
      double P=C-sq(w-c.p)+sq(m/(i*h)-c.a)-al*log(max(1e-200,sq(c.f)));
      double df=relax*(rhs(&Site::f)/(D+h*h*P)-c.f);
      df=max(-.95*c.f,df);c.f+=df;
      delta=max({delta,abs(df),abs(da)});
    }
    if(delta<(g>.05?1e-9:1e-11)) break;
    if(!isfinite(w)||abs(w)>100||w<0) return 1;
  }
  moments();
  double maxP=0,maxA=0,radPeak=0;
  double E=0,T=0,P=0,K=0,M=0,maxFlux=0,res=0,peak=0,fc=0;
  for(int i=1;i<n;i++)for(int j=0;j<n;j++){
    auto &c=at(i,j);
    double v=w-c.p,u=wt(i,j)*sq(c.f),d=m/(i*h)-c.a;
    double lap=((1+.5/i)*at(i+1,j).f+(1-.5/i)*at(i-1,j).f+at(i,j+1).f+at(i,abs(j-1)).f-4*c.f)/sq(h);
    T+=.5*u*v*v;
    P+=.5*u*(C+al-al*log(max(1e-200,sq(c.f))));
    K+=.5*(u*d*d-wt(i,j)*c.f*lap);
    M+=.5*u*c.a*d;
    E+=.5*u*c.p*v;
    maxFlux=max(maxFlux,abs(i*h*c.a));
    if(c.f>peak){peak=c.f;radPeak=i*h;}
    auto Lap=[&](double Site::*u){
      return ((1+.5/i)*(at(i+1,j).*u)+(1-.5/i)*(at(i-1,j).*u)+(at(i,j+1).*u)+(at(i,abs(j-1)).*u)-4*(c.*u))/sq(h);
    };
    maxP=max(maxP,abs(Lap(&Site::p)+g*v*sq(c.f)));
    maxA=max(maxA,abs(Lap(&Site::a)-c.a/sq(i*h)+g*d*sq(c.f)));
    res=max(res,abs(lap-(C+sq(d)-al*log(max(1e-200,sq(c.f)))-sq(v))*c.f));
    if(i==n-1||j==n-1) fc=max(fc,c.f);
  }
  double total=T+P+K+M+E;
  cout<<setprecision(14)<<iter<<" "<<delta<<" "<<w<<" "<<Q<<" "<<total<<" "<<M<<" "<<E<<" "<<(3*T-K-3*P+M+E)/total<<" "<<mu<<" "<<maxFlux<<" "<<2*pi*5*at(lround(5/h),0).a<<" "<<peak<<" "<<res<<" "<<fc<<" "<<maxP<<" "<<maxA<<" "<<radPeak<<" "<<2*pi*10*at(lround(10/h),0).a<<" "<<2*pi*20*at(lround(20/h),0).a<<"\n";
}
