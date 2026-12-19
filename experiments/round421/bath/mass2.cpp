#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
using namespace std;
const int B=25;
int main(int argc,char**argv){
 int l=atoi(argv[1]); double amp=atof(argv[2]),seed=atof(argv[3]),h=atof(argv[4]),dt=atof(argv[5]);
 double wamp=argc>7?atof(argv[7]):0,wk=argc>8?atof(argv[8]):0,wr0=argc>9?atof(argv[9]):0,ww=argc>10?atof(argv[10]):1;
 vector<double>d(20011);FILE*f=fopen(argv[6],"rb"); if(!f||fread(d.data(),8,d.size(),f)!=d.size())return 2;
 int N=lround(920/h),L=(N+2)*B,n=int(d[8]); double m=d[0],A=d[1];
 vector<double>u(L),v(L),a(L),g(L),q(L);int j1[B],j2[B],j3[B],j4[B];
 for(int x=0;x<5;x++)for(int z=0;z<5;z++){
  int j=5*x+z;
  j1[j]=(j+5)%25;j2[j]=(j+20)%25;j3[j]=x*5+(z+x)%5;j4[j]=x*5+(z+5-x)%5;
  for(int i=1;i<=N+1;i++){
   double r=h*i;int k=lround(r*100);
   double psi=k<n?d[9+k]:0,s=k<n?d[9+n+k]:-m*A/(4*M_PI*r);
   double b=amp*psi*sqrt(10/m)*d[3+x];
   double wv=wamp*cos(wk*(r-wr0))*exp(-.5*(r-wr0)*(r-wr0)/(ww*ww));
   u[i*B+j]=r*(seed*s+b*cos(2*M_PI*z*l/5)+wv);
   v[i*B+j]=r*m*b*sin(2*M_PI*z*l/5);
  }
 }
 auto force=[&](){
  for(int i=1;i<N;i++){
   int o=i*B;double r=i*h;
   for(int j=0;j<B;j++){double X=1+u[o+j]/r;q[o+j]=X*X-1;}
   for(int j=0;j<B;j++){
    auto b=q.data()+o;int k=o+j;
    g[k]=(4*b[j]-b[j1[j]]-b[j2[j]]-b[j3[j]]-b[j4[j]])*.125;
    double left=i>1?u[k-2*B]:-u[k];
    a[k]=(-left+16*(u[k-B]+u[k+B])-30*u[k]-u[k+2*B])/(12*h*h)-(r+u[k])*.5*g[k];
   }
  }
 };
 force();
 for(int t=0;t<=lround(640/dt);t++){
  if(t%lround(.5/dt)==0){
   double E=0,D=0,bal=0,tr=0;
   for(int i=1;i<=lround(160/h);i++){
    double r=i*h,s=4*M_PI*r*r/B,e=0,dil=0,xx=0,xd=0,pr=0,xt=0,trd=0;
    for(int j=0;j<B;j++){
     int k=i*B+j;
     double X=1+u[k]/r,p=v[k]/r,b=((i>1?u[k-2*B]:-u[k])-u[k+2*B]+8*(u[k+B]-u[k-B]))/(12*h*r)-u[k]/(r*r);
     double V=q[k]*g[k]/8;
     e+=s*(.5*(p*p+b*b)+V);dil-=s*p*(r*b+X);
     xx+=X*X/B;xd+=X*b/B;xt+=X*p/B;pr+=s*(.5*(p*p+b*b)-V);
     trd+=(p*p-b*b-4*V)/B;
    }
    double rho_s=sqrt(xx);
    double w=h/3*(i%2?4:2);
    E+=w*e;D+=w*dil;bal+=w*(rho_s-1)*r*r;tr+=w*4*M_PI*r*r*trd;
    if(i%lround(40/h)==0&&r>=80){
     double rho=sqrt(xx),S=4*M_PI*r*r;
     printf("%.5f %.0f %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g\n",t*dt,r,E-h/3*e,D-h/3*dil,4*M_PI*r*(1-rho),S*xd/rho,S*xt/rho,S*xd,r*pr,3*bal/(r*r*r),tr);
    }
   }
  }
  for(int i=B;i<N*B;i++){v[i]+=.5*dt*a[i];u[i]+=dt*v[i];}
  force();
  for(int i=B;i<N*B;i++)v[i]+=.5*dt*a[i];
 }
}
