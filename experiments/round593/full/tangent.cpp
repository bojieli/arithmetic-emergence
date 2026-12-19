#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <fstream>
#include <random>
using namespace std;
int main(int argc,char** av){
 // input: samples over one fifth of a cycle, repeated by a shift z -> z+2
 const int L=atoi(av[2]),B=125*L,S=atoi(av[3]),cycles=atoi(av[4]);
 const double h=atof(av[5]),dt=atof(av[6]);
 int k=atoi(av[7]),cmp=atoi(av[8]),seed=atoi(av[9]);double pi=acos(-1.);
 const double g=(2-2*cos(2*pi*k/5))/8, f=cmp?(2-2*cos(4*pi*k/5))/8:g;
 vector<double> A(B*S/5),G(B*S/5),v(B),p(B),u(B),a(B),c(B),d(L),e(L),init(B);
 ifstream in(av[1],ios::binary);in.read((char*)A.data(),8*A.size());if(!in)return 1;
 int nn[125][4];
 auto id=[](int x,int y,int z){return ((x+5)%5*5+(y+5)%5)*5+(z+5)%5;};
 mt19937 gen(123+seed);
 normal_distribution<double> rnd;
 for(int i=0;i<125;i++){
  int x=i/25,y=i/5%5,z=i%5;
  nn[i][0]=id(x-1,y,z);nn[i][1]=id(x+1,y,z);
  nn[i][2]=id(x,y+1,z+x);nn[i][3]=id(x,y-1,z-x);
  double l=seed?rnd(gen):1,m=seed?rnd(gen):0;
  for(int j=1;j<L-1;j++){
   double r=j*h,env=r*exp(-.5*r*r/225);
   init[i*L+j]=v[i*L+j]=env*l;p[i*L+j]=.5*env*m;
   double q=(j*h-(L-1)*h+28)/28;
   d[j]=.6*pow(max(q,0.),3);
   e[j]=1/(1+.5*dt*d[j]);
  }
 }
 for(int t=0;t<S/5;t++) for(int i=0;i<125;i++){
  int b=t*B+i*L;
  for(int j=0;j<L;j++){
   double q=4*A[b+j]*A[b+j];
   for(int x:nn[i]){double y=A[t*B+x*L+j];q-=y*y;}
   G[b+j]=q/16;
  }
 }
 for(int t=0;t<=cycles*S;t++){
  int offset=t%(S/5)*B,shift=(2*(t/(S/5)))%5;
  auto idx=[&](int i){return offset+(i-i%5+(i+shift)%5)*L;};
  for(int i=0;i<125;i++){
   int b=idx(i);
   for(int j=0;j<L;j++)u[i*L+j]=v[i*L+j]*A[b+j];
  }
  for(int i=0;i<125;i+=5)for(int j=0;j<L;j++){
   int b=i*L+j;
   c[b]=(g-f)*.2*(u[b]+u[b+L]+u[b+2*L]+u[b+3*L]+u[b+4*L]);
  }
  for(int i=0;i<125;i++){
   int b=idx(i),s=i*L;
   int n0=nn[i][0]*L,n1=nn[i][1]*L,n2=nn[i][2]*L,n3=nn[i][3]*L;
   int z=(i-i%5)*L;
   for(int j=1;j<L-1;j++){
    int k=s+j;
    double lap=(16*(v[k-1]+v[k+1])-30*v[k]-(j==1?-v[k]:v[k-2])-(j==L-2?-v[k]:v[k+2]))/(12*h*h);
    double M=(.5+f)*u[k]-.125*(u[n0+j]+u[n1+j]+u[n2+j]+u[n3+j])+c[z+j];
    a[k]=lap-v[k]*G[b+j]-A[b+j]*M;
   }
  }
  if(t==0)for(int i=0;i<125;i++)for(int j=1;j<L-1;j++){
   int k=i*L+j;
   p[k]-=.5*dt*(a[k]-d[j]*p[k]);
  }
  if(t%S==0 || (!seed && t<S*4 && t%(S/10)==0)){
   double norm=0,core=0,power=0,ov=0,all=0,real=0,imag=0;
   for(int i=0;i<125;i+=5)for(int j=1;j<L-1;j++){
    double re=0,im=0;
    for(int z=0;z<5;z++){
     int k=(i+z)*L+j;
     double pp=(p[k]+.5*dt*a[k])*e[j];
     double val=v[k]*v[k]+4*pp*pp;
     norm+=val;if(j*h<=40)core+=val;
     all+=v[k]*v[k];ov+=init[k]*v[k];
     re+=v[k]*cos(4*pi*z/5);im+=v[k]*sin(4*pi*z/5);
    }
    power+=.4*(re*re+im*im);
    if(i==0&&j==1){real=.4*re/h;imag=.4*im/h;}
   }
   printf("%.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g\n",t*dt,norm,core,power,ov,all,real,imag);
  }
  for(int i=0;i<125;i++)for(int j=1;j<L-1;j++){
   int k=i*L+j;
   p[k]=((1-.5*dt*d[j])*p[k]+dt*a[k])*e[j];v[k]+=dt*p[k];
  }
 }
}
