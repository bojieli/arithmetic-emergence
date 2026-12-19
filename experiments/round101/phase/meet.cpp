#include <vector>
#include <cmath>
#include <cstdio>
#include <algorithm>
using namespace std;
int main(int argc,char**argv){
 int L=atoi(argv[1]),N=5*L,q=atoi(argv[2]);
 const int X=50,Y=25;
 const double tau=2*acos(-1.);
 auto id=[=](int x,int y,int z,int w){return (((x*Y+y)*5+z)*N+w);};
 for(int a=-1;a<5;a++)for(int b=-1;b<5;b++){
  vector<double> u(X*Y*5*N),v(u.size());
  int origin,pilots;
  double alpha,beta,plus,minus;
  if(scanf("%lf%lf%lf%lf%d%d",&alpha,&beta,&plus,&minus,&origin,&pilots)!=6)return 1;
  if(a>=0)for(int z=0;z<5;z++)for(int w=0;w<N;w++)
  {
    u[id(a,0,z,w)]=.25*cos(tau*((4*w+L*z)%N)/N+alpha);
    if(pilots){
     u[id(20,0,z,w)]=.25*cos(tau*((34*w+L*z)%N)/N+plus);
     u[id(35,0,z,w)]=.25*cos(tau*((-26*w+L*z+26*N)%N)/N+minus);
    }
  }
  if(b>=0){
   int sep=2;while(sep%5!=b)sep+=2;
   for(int x=0;x<X;x++)for(int z=0;z<5;z++)for(int w=0;w<N;w++)
    u[id(x,sep,z,w)]=.25*cos(tau*((3*w+2*L*z)%N)/N+beta);
  }
  for(int t=0;t<=6;t++){
   vector<double> profile(N);
   for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int z=0;z<5;z++){
    int o=id(x,y,z,0),r=id((x+1)%X,y,z,0),l=id((x+X-1)%X,y,z,0);
    int f=id(x,(y+1)%Y,(z+q*x+50)%5,0),d=id(x,(y+Y-1)%Y,(z-q*x+50)%5,0);
    for(int w=0;w<N;w++){
     double g=u[o+w];profile[w]+=.2*g;
     if(t==6)continue;
     double sum=u[r+w]+u[l+w]+u[f+w]+u[d+w]+u[o+(w+1==N?0:w+1)]+u[o+(w?w-1:N-1)];
     v[o+w]=1.72*g-v[o+w]+.04*sum+(g==0?0:.004*g*log(max(g*g,1e-100)));
    }
   }
   for(int w=0;w<L;w++)fwrite(&profile[(w+origin)%N],sizeof(double),1,stdout);
   u.swap(v);
  }
 }
}
