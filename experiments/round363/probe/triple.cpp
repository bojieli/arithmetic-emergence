#include <vector>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
#include <array>
#include <cassert>
using namespace std;
using V=vector<double>;
constexpr double pi=3.14159265358979323846;
inline double ce(double q){
 return 1+q*(1+q*(.5+q*(-1./6+q*(-7./24+q*(-1./40+q*(97./720+q*(55./1008+q*(-2063./40320+q*(-143./3456)))))))));
}
template<int law> inline double c(double q){
 if constexpr(law==0)return 1;
 if constexpr(law==1)return ce(q);
 return exp(tanh(q));
}
struct World{
 int X,Y,W,N,S,Z;V q,p,e;vector<array<int,16>> tab;
 int at(int x,int y,int z)const{return (((x+X)%X*Y+(y+Y)%Y)*5+(z+1000)%5)*S+8;}
 World(int X,int W):X(X),Y(X),W(W),N(5*X*X),S(W+16),Z(N*S),q(Z),p(Z),e(Z),tab(N){
  int da[4]={1,4,5,6};
  for(int x=0;x<X;x++)for(int y=0;y<Y;y++)for(int z=0;z<5;z++){
   int r=at(x,y,z)/S;
   for(int j=0;j<4;j++){
    int a=da[j];int l=4*j;
    tab[r][l]=at(x+a,y,z);tab[r][l+1]=at(x-a,y,z);
    tab[r][l+2]=at(x,y+a,z+a*x);tab[r][l+3]=at(x,y-a,z-a*x);
   }
  }
 }
 template<int law> double step(double h,double kick,bool energy){
  double E=0;
  for(int i=0;i<N;i++){
   double *u=q.data()+8+i*S;
   for(int j=-6;j<0;j++){u[j]=u[W+j];u[W+6+j]=u[6+j];}
  }
  for(int i=0;i<N;i++){
   auto t=tab[i].data();double *x=q.data()+8+i*S,*u=q.data(),*m=p.data()+8+i*S,*v=e.data()+8+i*S;
   #pragma omp simd reduction(+:E)
   for(int j=0;j<W;j++){
    double L=6.24*x[j]
     -.96*(x[j-1]+x[j+1]+u[t[0]+j]+u[t[1]+j]+u[t[2]+j]+u[t[3]+j])
     -.12*(x[j-4]+x[j+4]+u[t[4]+j]+u[t[5]+j]+u[t[6]+j]+u[t[7]+j])
     -.04*(x[j-5]+x[j+5]+u[t[8]+j]+u[t[9]+j]+u[t[10]+j]+u[t[11]+j])
     +.08*(x[j-6]+x[j+6]+u[t[12]+j]+u[t[13]+j]+u[t[14]+j]+u[t[15]+j]);
    double a=c<law>(x[j]);
    m[j]-=kick*a*L;
    if(energy)E+=.5*(m[j]*m[j]+x[j]*L);
    double d=h*m[j],b=c<law>(x[j]+.5*d*a),f=c<law>(x[j]+.5*d*b),g=c<law>(x[j]+d*f);
    v[j]=x[j]+(d/6)*(a+2*b+2*f+g);
   }
  }
  if(h!=0)q.swap(e);return E/5.;
 }
};
int main(int argc,char**argv){
 int X=atoi(argv[1]),W=atoi(argv[2]),d=atoi(argv[3]),law=atoi(argv[4]);double h=atof(argv[5]),A=atof(argv[6]),B=atof(argv[7]);
 World u(X,W);
 double src[25],pr[25];
 if(fread(src,8,25,stdin)!=25||fread(pr,8,25,stdin)!=25)return 1;
 auto env=[](int j){return abs(j)<10?pow(cos(pi*j/20),4):0.;};
 double E0=0,Es=0;
 for(int x=-9;x<=9;x++)for(int y=-9;y<=9;y++)for(int z=0;z<5;z++)for(int w=-9;w<=9;w++){
  double b=env(x)*env(y)*env(w);int r=5*((x+5*X)%5)+z;
  double a=b*A*src[r],c=b*B*pr[r];E0+=.1*(a*a+c*c);Es+=.1*a*a;
  u.p[u.at(x,y,z)+W/2+w]=a;u.p[u.at(x,y,z)+W/2+w+d]=c;
 }
 double vmax=0;
 for(int k=0;k<=lround(49/h);k++){
  bool last=k==lround(49/h);
  if(k%8==0||last)for(double v:u.q)vmax=max(vmax,abs(v));
  double r[15];
  for(int z=0;z<5;z++){
   r[z]=u.q[u.at(0,0,z)+W/2+d];r[5+z]=u.q[u.at(0,0,z)+W/2];r[10+z]=u.q[u.at(0,0,z)+W/2-d];
  }
  fwrite(r,8,15,stdout);
  double e=1/(2-cbrt(2.)),f=1-2*e;
  double E;
  if(last)E=u.step<1>(0,.5*e*h,true);
  else{
    u.step<1>(e*h,(k?1.:.5)*e*h,false);
    u.step<1>(f*h,.5*(e+f)*h,false);
    u.step<1>(e*h,.5*(e+f)*h,false);
  }
  if(last){double f[4]={E0,Es,E,vmax};fwrite(f,8,4,stdout);}
 }
}
