#include "tile.inc"
#include "local.inc"
using Grid=array<Z,25>;
constexpr double delta=tau/5;
inline int idx(int x,int y){return (x+5)%5*5+(y+5)%5;}
int main(){
 double launch[8];for(double &v:launch)cin>>v;
 double lam=2-2*cos(delta),step=.025;
 for(int m:{1,2})for(int a=0;a<5;a++)for(int b=0;b<5;b++){
  int off=4*(m-1);
  Grid X{},P{},Y{},Q{},V{},R{},phase{};
  for(int x=0;x<5;x++){
   X[idx(a,0)]=launch[off];P[idx(a,0)]=launch[off+1];
   int j=idx(x,m==1?b:3*b);Y[j]=launch[off+2];Q[j]=launch[off+3];
   phase[x]=polar(1.,delta*m*x);
  }
  auto lap=[&](const Grid& U,int charge){
   Grid l{};
   for(int i=0;i<25;i++){
    int x=i/5,y=i%5;Z s=charge?phase[x]:1.;
    l[i]=4.*U[i]-U[idx(x+1,y)]-U[idx(x-1,y)]-s*U[idx(x,y+1)]-conj(s)*U[idx(x,y-1)];
   }
   return l;
  };
  for(int n=0;n<1597;n++){
   double gn=g[n%4],dt=step*(n?1:.5)*gn*gn*K,fac=step/(gn*g[(n+1)%4]);
   auto lx=lap(X,1),ly=lap(Y,1),lv=lap(V,0);
   Grid J{},xy{};
   for(int i=0;i<25;i++)xy[i]=conj(X[i])*Y[i];
   auto lxy=lap(xy,0);
   for(int i=0;i<25;i++)J[i]=.5*(conj(lx[i])*Y[i]+conj(X[i])*ly[i]-lxy[i]);
   auto lj=lap(J,0);
   for(int i=0;i<25;i++){
    P[i]-=dt*lx[i];Q[i]-=dt*(ly[i]+lam*Y[i]);
    R[i]+=dt*(-lv[i]-lam*V[i]+gn*(J[i]-K/(64*C)*(lj[i]+lam*J[i])));
    X[i]+=fac*P[i];Y[i]+=fac*Q[i];V[i]+=fac*R[i];
   }
   if((n+1)%8==5){
    for(int p=0;p<5;p++){
     Z v{};for(int i=0;i<25;i++)if(panel(i/5,i%5,p))v+=V[i];
     v/=countxy[p];fwrite(&v,sizeof(Z),1,stdout);
    }
   }
  }
 }
}
