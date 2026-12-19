#include <algorithm>
#include <array>
#include <complex>
#include <cmath>
#include <cstdio>
using namespace std;
using Z=complex<double>;
constexpr double K=.20890894205034952,C=12*(1+K),A=84.79318771573914,B=35.209983648649875;
using V=array<Z,40>;
using Mat=array<V,40>;
double F(double x){return x*(.2*log(abs(x))-1);}
double D(double x){return .2*log(abs(x))-.8;}
void local(double phi,Mat& m,int start,Z phase){
 double u=A,v=B,x=phi,y=phi;
 for(int k=0;k<4;k++){
  double a=D(u+x),b=D(u-x),c=D(v+y),d=D(v-y);
  double g=(a+b)/2,j=(a-b)/2,l=(c+d)/2,p=(c-d)/2;
  double r=F(u+x),t=F(u-x),z=F(v+y),w=F(v-y);
  double s0=25*(v-u)+C*u-(r+t)/2;
  double s1=25*(u-3*v)+C*v-(z+w)/2;
  double s2=50*(y-x)-(r-t)/2+(z-w)/2;
  double h=C-25-g,jj=C-75-l,ft=h*jj-625;
  double du=(-s0*jj+25*s1)/ft;
  double dv=(-s1*h+25*s0)/ft;
  double nu=(j*jj+25*p)/ft,nv=(-p*h-25*j)/ft;
  double dx=(s2-j*du+p*dv)/(100+g+l+j*nu-p*nv);
  u+=du+nu*dx;v+=dv+nv*dx;x+=dx;y-=dx;
 }
 double pars[4]={u,v,-v,-u},ord[4]={x,y,y,x};
 for(int i=0;i<4;i++){
  int r=start+i,s=r+4;
  double a=D(ord[i]+pars[i]),b=D(ord[i]-pars[i]),q=(a+b)/2,o=(a-b)/2;
  m[r][r]+=50+q-3*(1+K);
  m[s][s]+=C-50-q-3*(1+K);
  m[r][s]+=o;m[s][r]-=o;
  int j=(i+1)%4;
  Z a1=i==3?phase:Z(1),b1=i==3?-phase:Z(1);
  m[r][start+j]-=25.*a1;m[start+j][r]-=25.*conj(a1);
  m[s][start+4+j]+=25.*b1;m[start+4+j][s]+=25.*conj(b1);
 }
}
// Pivot solve m[40,40] times [W,b]=[T,rhs].
void solve(Mat&m,Mat&W,V&b){
 for(int i=0;i<40;i++){
  int k=i;
  for(int j=i+1;j<40;j++)if(norm(m[j][i])>norm(m[k][i]))k=j;
  if(k!=i){swap(m[k],m[i]);swap(W[k],W[i]);swap(b[k],b[i]);}
  Z z=1./m[i][i];
  for(int j=0;j<40;j++) W[i][j]*=z;
  b[i]*=z;
  for(int j=i+1;j<40;j++)m[i][j]*=z;
  for(int j=i+1;j<40;j++){
   Z y=m[j][i];
   b[j]-=y*b[i];
   for(int k=i+1;k<40;k++)m[j][k]-=y*m[i][k];
   for(int k=0;k<40;k++)W[j][k]-=y*W[i][k];
  }
 }
 for(int i=39;i>=0;i--)for(int j=i+1;j<40;j++){
  b[i]-=m[i][j]*b[j];
  for(int k=0;k<40;k++)W[i][k]-=m[i][j]*W[j][k];
 }
}
Z readz(){
 double x,y;
 if(scanf("%lf%lf",&x,&y)!=2)abort();
 return {x,y};
}
int rev(int i){return 32-i/8*8+i%8;}
int main(){
 double H;scanf("%lf",&H);
 Z phase=readz();
 Mat leads{};
 V source{},measure[2]{};
 for(V &row:leads)for(Z&x:row)x=readz();
 for(Z&x:source)x=readz();
 for(V &row:measure)for(Z&x:row)x=readz();
 int N;double gain;
 while(scanf("%d%lf",&N,&gain)==2){
  V rhs=source;
  Mat m=leads;
  Z refl[2]={};
  V meas[2]={measure[0],measure[1]};
  for(int k=0;k<N;k+=5){
   Mat W{};
   for(int i=0;i<40;i++){
    W[i][i]=1.5;
    if(i>=32)W[i][i-32]=1.5*K;
    if(i>=8)m[i][i-8]+=1.5*K;
    if(i<32)m[i][i+8]+=1.5*K;
    if(k+5==N)for(int j=0;j<40;j++)m[i][j]+=leads[rev(i)][rev(j)];
   }
   for(int i=0;i<5;i++){
    double t=(k+i+.5)/N,s=min(1.,4*min(t,1-t));
    double phi=gain*H*s*s*s*(10+s*(-15+6*s))/(.2*N*(1+t));
    local(phi,m,8*i,phase);
   }
   solve(m,W,rhs);
   for(int z=0;z<2;z++){
    V now{};
    for(int i=0;i<40;i++){
     refl[z]+=meas[z][i]*rhs[i];
     for(int j=0;j<40;j++)now[j]-=meas[z][i]*W[i][j];
    }
    meas[z]=now;
   }
   if(k+5==N)break;
   for(int i=0;i<40;i++){
    rhs[i]*=-1.5;
    if(i<8)rhs[i]-=1.5*K*rhs[i+32];
    for(int j=0;j<40;j++){
     m[i][j]=-1.5*W[i][j];
     if(i<8)m[i][j]-=1.5*K*W[i+32][j];
    }
   }
  }
  // Remove known incident wave from reflected amplitudes by the vacuum calibration in Python.
  for(int z=0;z<2;z++){
   Z t=0;for(int j=0;j<40;j++)t+=measure[z][j]*rhs[rev(j)];
   printf("%.17g %.17g ",t.real(),t.imag());
  }
  for(Z z:refl)printf("%.17g %.17g ",z.real(),z.imag());
  printf("\n");fflush(stdout);
 }
}
