#include <vector>
#include <cmath>
#include <cstdio>
#include <algorithm>
#include <cstdint>
using namespace std;
constexpr int J=16,R=5*J+10,N=2*R+1;
constexpr double h=.19671567867310397,A=84.7944954564049,B=35.207678554106884;
int idx(int x,int y,int w){return (x+R)+N*(y+R)+N*N*(w+R);}
double phase_sign(int x,int y,int j){
 uint32_t u=(x+256)+512u*(y+256)+262144u*(2*j)+1845170039u;
 u^=u>>16;u*=0x7feb352du;u^=u>>15;u*=0x846ca68bu;u^=u>>16;
 return u<0x80000000u?-1:1;
}
int main(){
 for(int phase=0;phase<8;phase++){
  vector<double>u(N*N*N),p(u.size());
  for(int c:{-1,1})for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)for(int w=-1;w<=1;w++)
    u[idx(c+x,y,w)]+=-c*(2-abs(x))*(2-abs(y))*(2-abs(w))/64.;
  vector<double>diff(5*N*N);
  for(int a=0;a<5;a++)for(int x=-R;x<=R;x++)for(int y=-R;y<=R;y++){
    double theta=2*acos(-1.)*(5*a*x+y)/25;
    diff[(a*N+y+R)*N+x+R]=.8*((x+y+5)%2?-1.:1.)*(cos(theta+.01*phase_sign(x,y,phase))-cos(theta));
  }
  for(int t=0;t<J;t++){
    int j=(phase+2+t)%4;
    double ap=(j==0||j==3)?A:B;
    double fp=.1*log(ap*ap)-.8;
    int d=4+5*(t+1);
    for(int w=-d;w<=d;w++){
      int r=d-abs(w);
      for(int y=-r;y<=r;y++){
        int z=r-abs(y);
        for(int x=-z;x<=z;x++){
          int i=idx(x,y,w);
          double lap=-7.5*u[i];
          for(int j:{1,N,N*N})lap+=.25*(u[i-j]+u[i+j])+u[i-5*j]+u[i+5*j];
          p[i]=2*u[i]-p[i]+h*h*(lap+fp*u[i]);
        }
      }
    }
    swap(p,u);
    for(int a=0;a<5;a++){
      double v=0;
      for(int y=-d;y<=d;y++)for(int x=-d;x<=d;x++)v+=u[idx(x,y,5)]*diff[(a*N+y+R)*N+x+R];
      printf("%.17g\n",v);
    }
  }
 }
}
