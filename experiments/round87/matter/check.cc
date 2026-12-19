#include <iostream>
#include <iomanip>
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
int main(){
 const double K=.20890894205034952,pi=acos(-1.),A=84.79318771573914;
 int m,n,steps,top,id;
 double sigma,k,amp,speed,freq,a,b,cell[5];
 while(cin>>id>>m>>n>>steps>>top>>sigma>>k>>amp>>speed>>freq>>a>>b){
  for(double&v:cell)cin>>v;
  int size=m*m*n*5;
  vector<double> u(size),p(size),next(size);
  auto idx=[&](int x,int y,int w,int z){
    return ((((w+n)%n*m+(y+m)%m)*m+(x+m)%m)*5+(z+5)%5);
  };
  for(int w=0;w<n;w++)for(int y=0;y<m;y++)for(int x=0;x<m;x++)for(int z=0;z<5;z++){
    int i=idx(x,y,w,z);
    double W=w>n/2?w-n:w,trans=.04*(pow(min(x,m-x),2)+pow(min(y,m-y),2));
    int sign=(x+y+w)%2?-1:1;
    double theta=k*W+2*pi*z/5;
    double v=amp*cell[x%5]*(top<0?sign:1);
    double env=exp(-(trans+.04*W*W)/(2*sigma*sigma));
    double old=exp(-(trans+.04*pow(W+speed,2))/(2*sigma*sigma));
    u[i]=A*sign+env*v*cos(theta);
    p[i]=A*sign+old*v*(a*cos(theta)-b*sin(theta));
  }
  for(int t=0;t<=steps;t++){
    if(t%8==0){
     vector<long double> m1(n),m2(n),choose(n),rad(n),fundamental(n);
     for(int w=0;w<n;w++)for(int y=0;y<m;y++)for(int x=0;x<m;x++){
      double avg=0,real=0,im=0;
      for(int z=0;z<5;z++)avg+=u[idx(x,y,w,z)]/5;
      double val=0;
      for(int z=0;z<5;z++){
       double diff=u[idx(x,y,w,z)]-avg;
       val+=diff*diff;
       real+=diff*cos(2*pi*z/5);im+=diff*sin(2*pi*z/5);
      }
      double tr=.04*(pow(min(x,m-x),2)+pow(min(y,m-y),2));
      m1[w]+=val;m2[w]+=val*val;rad[w]+=val*tr;
      fundamental[w]+=.4*(real*real+im*im);
      if(tr<=4*sigma*sigma+1e-10)choose[w]+=val;
     }
     long double c=0,s=0;
     for(int j=0;j<n;j++){c+=m1[j]*cos(2*pi*j/n);s+=m1[j]*sin(2*pi*j/n);}
     double center=atan2(s,c)*n/(2*pi);
     long double y[7]={};
     for(int j=0;j<n;j++){
      double d=.2*remainder(j-center,double(n));
      y[0]+=m1[j];y[1]+=m2[j];y[2]+=rad[j];
      if(abs(d)<=2*sigma+1e-10)y[3]+=choose[j];
      y[4]+=fundamental[j];y[5]+=m1[j]*d*d;
     }
     y[6]=hypot(c,s);
     cout<<setprecision(17)<<id<<" "<<t<<" "<<center*.2;
     for(auto v:y)cout<<" "<<double(.008*v);
     cout<<"\n";
    }
    if(t==steps)break;
    for(int w=0;w<n;w++)for(int y=0;y<m;y++)for(int x=0;x<m;x++)for(int z=0;z<5;z++){
      int i=idx(x,y,w,z);
      double v=u[i],S=0;
      for(int j:{-5,-1,1,5}){
       double wt=abs(j)==1?K:1;
       S+=wt*(u[idx(x+j,y,w,z)]+u[idx(x,y+j,w,z+(j*x)%5)]+u[idx(x,y,w+j,z)]-3*v);
      }
      next[i]=2*v-p[i]+.04*(S+v*(-1+.2*log(abs(v))));
    }
    p.swap(u);u.swap(next);
  }
 }
}
