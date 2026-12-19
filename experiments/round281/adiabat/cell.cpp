#include "cellheader.hpp"
using Real5=array<double,5>;
using Sheet=array<Real5,125>;
int wrap(int a){return (a%5+5)%5;}
int id(int x,int y,int w){return 25*wrap(x)+5*wrap(y)+wrap(w);}
void test(int n,int r,int s,int j){
 Data d(r,n);
 Sheet a,b;
 for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int w=0;w<5;w++)for(int z=0;z<5;z++){
  Z t=polar(1.,r*tau*z/5);
  a[id(x,y,w)][z]=real(t*d.x[x][j]);
  b[id(x,y,w)][z]=real(t*d.p[x][j]);
 }
 int len=128*n*n;
 double k=K/(n*n);
 double worst=0;
 for(int h=0;h<len;h++){
  double t=tau*(s==1?h:(len-h)%len)/len;
  double angle[]={.22*cos(t),.22*sin(t)};
  // Each T acts on all five real counter components by exact trig interpolation.
  double T[2][2][2][5];
  for(int axis:{0,1})for(int sign:{0,1})for(int far:{0,1})for(int z=0;z<5;z++){
   double delta=(sign?1:-1)*(far?5:1)*angle[axis]-z*tau/5;
   T[axis][sign][far][z]=(1+2*cos(delta)+2*cos(2*delta))*.2;
  }
  for(int l=0;l<4;l++){
   Sheet& X=l%2?b:a;Sheet& P=l%2?a:b;
   for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int w=0;w<5;w++){
    int i=id(x,y,w);
    for(int z=0;z<5;z++){
     double out=0;
     for(int far:{0,1}){
      double lap=6*X[i][z];
      for(int sign:{0,1}){
       int m=(sign?1:-1)*(far?5:1);
       lap-=X[id(x,y,w+m)][z];
       for(int dz=0;dz<5;dz++){
        lap-=T[0][sign][far][dz]*X[id(x+m,y,w)][wrap(z+dz)];
        lap-=T[1][sign][far][dz]*X[id(x,y+m,w)][wrap(z+dz+x*m)];
       }
      }
      out+=(far?1+K-k:k)*lap;
     }
     P[i][z]=drive[l]*X[i][z]-P[i][z]-.04*out;
    }
   }
  }
  d.block(Phase(r,t,0),k);
  for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int w=0;w<5;w++)for(int z=0;z<5;z++){
   Z u=polar(1.,r*tau*z/5);
   worst=max(worst,abs(real(u*d.x[x][j])-a[id(x,y,w)][z]));
   worst=max(worst,abs(real(u*d.p[x][j])-b[id(x,y,w)][z]));
  }
 }
 V X{},P{};
 for(int x=0;x<5;x++)for(int z=0;z<5;z++){
  Z u=polar(.4,-r*tau*z/5);
  X[x]+=u*a[id(x,0,0)][z];P[x]+=u*b[id(x,0,0)][z];
 }
 Z w=d.r0[j];
 Z z=(inner(d.s.v[j],P)-conj(w)*inner(d.s.v[j],X))/(w-conj(w));
 cout<<n<<" "<<r<<" "<<s<<" "<<j<<" "<<worst<<" "<<real(z)<<" "<<imag(z)<<"\n";
 assert(worst<1e-9);
}
int main(){
 cout<<setprecision(17);
 for(int n:{1,2})for(int r:{1,2,-1,-2})for(int s:{1,-1})test(n,r,s,abs(r)==2?3:2);
}
