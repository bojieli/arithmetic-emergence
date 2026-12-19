#include <cmath>
#include <iostream>
#include <complex>
#include <array>
#include <vector>
#include <iomanip>
#include <algorithm>
using namespace std;
using Z=complex<double>;
constexpr int N=4800,M=25,mid=N/2;
constexpr double tau=6.283185307179586476925,D=tau/5,K=.20890894205034952,C=12*(1+K),e=.125,dt=.025,k=K*e*e,h=1+K-k;
const double eta=1+.04*(.2*log(84.79318771573914)-.8),g[]={1,eta,eta,1},H=pow(.5*(1+1/eta),2),scale=H*(1+eta*eta)*.5,c=sqrt(scale*(1+K)),lam=(5-sqrt(5.))/2,om=sqrt(scale*K*lam);
int mod(int t){return (t%5+5)%5;}
int w(int t){return (t+N)%N;}
using R=array<double,M>;
using Field=array<Z,M>;
struct Edge{int j; Z z;};
Edge E[M][4];
Field psi;double normpsi=0;
double product(Z a,Z b){return a.real()*b.real()+a.imag()*b.imag();}
int main(int argc,char**argv){
 int a=atoi(argv[1]),b=atoi(argv[2]),v=atoi(argv[3]),mask=atoi(argv[4]);
 double gamma=atof(argv[5]),alpha=atof(argv[6]),beta=atof(argv[7]),late=atof(argv[8]),sep=atof(argv[9]);int offset=atoi(argv[10]);
 for(int j=0;j<M;j++){
  int x=j/5,y=j%5;
  E[j][0]={5*mod(x+1)+y,1.};E[j][1]={5*mod(x-1)+y,1.};
  E[j][2]={5*x+mod(y+1),polar(1.,D*x)};E[j][3]={5*x+mod(y-1),polar(1.,-D*x)};
  psi[j]=polar(y?(sqrt(5.)-1)/4:1.,D*mod(-2*x*y));normpsi+=norm(psi[j]);
 }
 // a and w contain the free first counter mode and the free second eigenmode.
 vector<Field> W2(N),V2(N),U(N),P(N),dU(N),dP(N);
 vector<Z> W4(N),V4(N),W(N),V(N),dW(N),dV(N);
 vector<R> m3(N),p3(N),S3(N),src3(N),mu(N),pi(N),S(N),src(N);
 for(int l=0;l<N;l++){
  double X=(l-mid)*dt;
  if(abs(X)<26.2){
   W[l]=polar(.15*pow(cos(tau*X/(4*26.2)),2),-.5*om*X*X/(34*c*c));
   V[l]=Z(0,-om/H)*W[l];
  }
  for(int q:{0,1,2}){
   if(!(mask&(1<<(q==2?3:q))))continue;
   double Y=X+(q?-(30+(q-1)*sep):30);
   if(abs(Y)>=2.5)continue;
   double t=tau*Y/10,sh=pow(cos(t),16),ds=-16*tau/10*sin(t)*pow(cos(t),15);
   Z z=polar(3.,(q==0?alpha:q==1?beta:late)+D*mod(q*(l-mid)));
   for(int j=0;j<M;j++)if((q==0&&j==a*5)||(q&&j%5==(q==1?b:v))){
    U[l][j]+=sh*z;P[l][j]+=(q?1.:-1.)*c*ds/H*z;
   }
  }
 }
 for(auto u:{&W,&V})for(int pass=0;pass<24;pass++){
  auto old=*u;
  for(int l=0;l<N;l++){
   Z z{};for(int t=-2;t<=2;t++)z+=old[w(l+t)];(*u)[l]=.2*z;
  }
 }
 vector<double> weight{1};
 for(int r=0;r<18;r++){
  vector<double> next(weight.size()+4);
  for(int i=0;i<(int)weight.size();i++)for(int z=0;z<5;z++)next[i+z]+=.2*weight[i];
  weight=next;
 }
 double mass=0;for(int l=-80;l<80;l++)mass+=pow(cos(tau*l/320),16);
 auto lap=[&](const vector<R>&f,int l,int j){
  double x=f[l][j],z=6*x-f[w(l+1)][j]-f[w(l-1)][j];
  for(auto a:E[j])z-=f[l][a.j];
  return k*z+h*(2*x-f[w(l+5)][j]-f[w(l-5)][j]);
 };
 for(int n=0;n<=1544;n++){
  if((n==1176||n>=1496)&&n%4==0){
   cout<<setprecision(17)<<n*dt;
   for(int slot:{1,2}){
    Z I{},A{},B{},F{},I0{};double power=0;
    for(int i=-36;i<=36;i++){
     int l=mid+i+offset;double m=0;Z u{};
     for(int j=0;j<M;j++){u+=U[l][j]+dU[l][j];m+=mu[l][j]+m3[l][j];}
     double t=mass*weight[i+36],r=norm(W[l])+2*product(W[l],dW[l]+W4[l])+norm(dW[l]);
     Z d=polar(t,-D*mod(i*slot));
     I+=d*r*dt;F+=d*m*(.01/8/25);A+=t*u*(.005/8/25);B+=d*u*(.005/8/25);power+=t*r*dt;
     I0+=d*norm(W[l])*dt;
    }
    for(Z z:{I,F,A,B})cout<<" "<<real(z)<<" "<<imag(z);
    cout<<" "<<power;
   }
   cout<<"\n";
  }
  if(n==1544)break;
  double gn=g[n%4],kick=dt*gn*gn/(e*e)*(n?1:.5),drift=dt/(gn*g[(n+1)%4]);
  for(int l=0;l<N;l++)for(int j=0;j<M;j++){
   double s=gn*(mu[l][j]-lap(mu,l,j)/C);
   S[l][j]=s;
   S3[l][j]=gn*(m3[l][j]-lap(m3,l,j)/C)-.5*s*s*s;
  }
  // Compute the mean source independently of the Taylor corrections.
  for(int l=0;l<N;l++){
   double zz=0;
   for(int d:{-1,1,-4,4})zz+=(abs(d)==1?.8:.2)*norm(W[l]-W[w(l+d)]);
   for(int j=0;j<M;j++){

    double den=zz*norm(psi[j]);
    for(auto a:E[j]){
     den+=norm(U[l][j]-a.z*U[l][a.j]);
     den+=norm(W[l])*norm(psi[j]-a.z*a.z*psi[a.j]);
    }
    for(int d:{-1,1,-4,4})den+=(abs(d)==1?.8:.2)*norm(U[l][j]-U[w(l+d)][j]);
    src[l][j]=gamma*.25*gn*k*den;
    double s=S[l][j],b=0;
    auto term=[&](int m,int i,Z t,double weight){
      double other=S[m][i],q=(s-other)/gn;
      Z t2=t*t;
      double cross=product(U[l][j]-t*U[m][i],dU[l][j]-t*dU[m][i])+product(psi[j]*W[l]-t2*psi[i]*W[m],W2[l][j]-t2*W2[m][i]);
      b+=weight*((s+other)*q+.5*gn*(q*q+cross));
    };
    for(auto a:E[j])term(l,a.j,a.z,1.);
    for(int d:{-1,1,-4,4})term(w(l+d),j,1.,abs(d)==1?.8:.2);
    src3[l][j]=gamma*k*(b-.375*gn*s*s*den);
   }
  }
  for(int l=0;l<N;l++){
   Z proj{},proj4{};
   for(int j=0;j<M;j++){
    double s=S[l][j];Z u=U[l][j],du=dU[l][j],lap0{},lap2{},t{},z{};
    for(auto a:E[j]){
     Z diff=u-a.z*U[l][a.j];lap0+=diff;lap2+=du-a.z*dU[l][a.j];
     double wt=s+S[l][a.j];t+=wt*diff;z+=wt*(psi[j]-a.z*a.z*psi[a.j])*W[l];
    }
    for(int d:{-1,1,-4,4}){
     int ll=w(l+d);double wt=(abs(d)==1?.8:.2)*(s+S[ll][j]);
     Z diff=u-U[ll][j];t+=wt*diff;z+=wt*psi[j]*(W[l]-W[ll]);
     if(abs(d)==1){lap0+=diff;lap2+=du-dU[ll][j];}
    }
    proj+=conj(psi[j])*z;
    Z lc{},corr{};
    auto add=[&](int m,int i,Z t,double weight,bool lap){
      Z diff=W2[l][j]-t*t*W2[m][i];
      if(lap)lc+=diff;
      corr+=weight*((s+S[m][i])*diff+(S3[l][j]+S3[m][i])*(psi[j]*W[l]-t*t*psi[i]*W[m]));
    };
    for(auto a:E[j])add(l,a.j,a.z,1.,true);
    for(int d:{-1,1,-4,4})add(w(l+d),j,1.,abs(d)==1?.8:.2,abs(d)==1);
    proj4+=conj(psi[j])*corr;
    V2[l][j]+=kick*(k*(gamma*z-lc)-h*(2.*W2[l][j]-W2[w(l+5)][j]-W2[w(l-5)][j]));
    p3[l][j]+=kick*(src3[l][j]-lap(src3,l,j)/C-lap(m3,l,j));
    P[l][j]-=kick*(k*lap0+h*(2.*u-U[w(l+5)][j]-U[w(l-5)][j]));
    dP[l][j]-=kick*(k*(lap2-gamma*t)+h*(2.*du-dU[w(l+5)][j]-dU[w(l-5)][j]));
    pi[l][j]+=kick*(src[l][j]-lap(src,l,j)/C-lap(mu,l,j));
   }
   auto L=[&](const vector<Z>&x){
    return k*((2+lam)*x[l]-x[w(l+1)]-x[w(l-1)])+h*(2.*x[l]-x[w(l+5)]-x[w(l-5)]);
   };
   V4[l]+=kick*(gamma*k*proj4/normpsi-L(W4));V[l]-=kick*L(W);dV[l]+=kick*(gamma*k*proj/normpsi-L(dW));
  }
  for(int l=0;l<N;l++){
   W4[l]+=drift*V4[l];W[l]+=drift*V[l];dW[l]+=drift*dV[l];
   for(int j=0;j<M;j++){U[l][j]+=drift*P[l][j];dU[l][j]+=drift*dP[l][j];mu[l][j]+=drift*pi[l][j];m3[l][j]+=drift*p3[l][j];W2[l][j]+=drift*V2[l][j];}
  }
 }
}
