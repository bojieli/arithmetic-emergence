// Interval coefficients of the limiting ODE in powers of T^2.
// All floating point operations in coefficient arithmetic expand out by one ulp.
// Requires IEEE elementary arithmetic and -ffp-contract=off, no fast-math.
#include <cmath>
#include <cstdio>
#include <array>
#include <cassert>
#include <algorithm>
using namespace std;
struct I{double l,r; I(double v=0):l(v),r(v){} I(double a,double b):l(a),r(b){assert(l<=r);}};
double dn(double a){return nextafter(a,-INFINITY);}double up(double a){return nextafter(a,INFINITY);}
I wider(double a){return {dn(a),up(a)};}
I operator+(I x,I y){return {dn(x.l+y.l),up(x.r+y.r)};}
I operator-(I x,I y){return {dn(x.l-y.r),up(x.r-y.l)};}
I operator*(I x,I y){
 double a=x.l*y.l,b=x.l*y.r,c=x.r*y.l,d=x.r*y.r;
 return {dn(min({a,b,c,d})),up(max({a,b,c,d}))};
}
I inv(I x){assert(x.l>0);return {dn(1/x.r),up(1/x.l)};}
constexpr int N=625,degree=20;
using Field=array<I,N>;
using Series=array<Field,degree+1>;
Series u,s,mass;
struct Phase{I g; Series r,t,p,B;};
Phase phase[2];
int id(int x,int y,int w,int z){return ((x+5)%5*5+(y+5)%5)*25+(w+5)%5*5+(z+25)%5;}
array<array<int,6>,N> adj;
I cosine[]={1,wider(.30901699437494745),wider(-.8090169943749475),wider(-.8090169943749475),wider(.30901699437494745)};
int main(){
 I eta(1.00352172164823,1.00352172164825),H=(1+inv(eta))*(1+inv(eta))*.25;
 I stiffness=wider(.20890894205034952)*H,lin=stiffness*(1+eta*eta)*.5,nonlin=stiffness*wider(.001)*.5;
 phase[0].g=1;phase[1].g=eta;
 for(int q:{0,1,2})for(int b:{0,1,2}){
  for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int w=0;w<5;w++)for(int z=0;z<5;z++){
   int i=id(x,y,w,z);
   u[0][i]=wider(.1)*((x==0&&y==0?cosine[z]:I(0))+(y==b?cosine[(z+w)%5]:I(0)));
   adj[i]={id(x+1,y,w,z),id(x-1,y,w,z),id(x,y+1,w,z+q*x),id(x,y-1,w,z-q*x),id(x,y,w+1,z),id(x,y,w-1,z)};
  }
  I coeff[2][degree+1];
  for(int n=0;n<=degree;n++){
   I h,h0;
   for(int i=0;i<N;i+=5){
    I v;
    for(int j=i;j<i+5;j++)v=v+u[n][j];
    v=v*inv(5);
    for(int j=i;j<i+5;j++)s[n][j]=v;
    h=h+cosine[(i/5)%5]*v; if(i/25%5==0)h0=h0+cosine[(i/5)%5]*v;
   }
   coeff[0][n]=h*2*inv(125);coeff[1][n]=h0*2*inv(25);
   if(n==degree)break;
   for(auto&f:phase){
    for(int i=0;i<N;i++){
     I R,T,P,B;
     // s[0] vanishes exactly by the launch. Higher neutral coefficients are projected above.
     for(int j=1;j<n;j++)R=R+s[j][i]*s[n-j][i];
     f.r[n][i]=f.g*f.g*R;
     if(!n){T=1;P=1;}
     else{
      for(int j=1;j<=n;j++){
       T=T+(.5*j-n)*f.r[j][i]*f.t[n-j][i];
       P=P+(-.5*j-n)*f.r[j][i]*f.p[n-j][i];
      }
      T=T*inv(n);P=P*inv(n);
     }
     f.t[n][i]=T;f.p[n][i]=P;
     for(int j=1;j<=n;j++)B=B+s[j][i]*f.t[n-j][i];
     f.B[n][i]=f.g*B;
    }
   }
   for(int i=0;i<N;i+=5){
    I m;
    for(int k=i;k<i+5;k++)for(int j:adj[k])for(int h=0;h<=n;h++)
     m=m+(u[h][k]-u[h][j])*(u[n-h][k]-u[n-h][j]);
    for(int k=i;k<i+5;k++)mass[n][k]=m*inv(10);
   }
   for(int i=0;i<N;i++){
    I lap,acc;
    for(int j:adj[i])lap=lap+(u[n][i]-u[n][j]);
    for(auto&f:phase){
     I force;
     for(int h=0;h<=n;h++){
      force=force+f.g*f.p[h][i]*mass[n-h][i];
      if(h)for(int j:adj[i])force=force+(f.B[h][i]+f.B[h][j])*(u[n-h][i]-u[n-h][j]);
     }
     acc=acc+f.g*f.g*force;
    }
    u[n+1][i]=(nonlin*acc-lin*lap)*inv((2*n+2)*(2*n+1));
   }
  }
  int leading=b==2?2:1,sign=b==0?1:-1;
  I t2=wider(.64),rad=wider(1.6),scale=1,tail=.25;
  for(int n=0;n<degree+1;n++){
   tail=tail*inv(rad*rad);
   if(n>=leading)tail=tail*t2;
  }
  tail=tail*inv(wider(.75));
  for(int row:{0,1}){
  I bound,value;
  for(int n=degree;n>=leading;n--){
   I x=coeff[row][n]*sign;
   bound=bound*I(0,t2.r)+x;
   value=value*t2+x;
  }
  bound=bound+I(-tail.r,tail.r);value=value+I(-tail.r,tail.r);
  for(int j=0;j<leading;j++)value=value*t2;
  // For each sign-adjusted Taylor coefficient series, report leading coefficient,
  // Cauchy tail scaled by T^(2*leading), uniform lower bound, and value at .8.
  printf("%d %d %d %.17g %.17g %.17g %.17g %.17g %.17g\n",row,q,b,coeff[row][leading].l,coeff[row][leading].r,tail.r,bound.l,value.l,value.r);
  }
 }
}
