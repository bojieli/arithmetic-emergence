#include <cstdio>
#include <cmath>
#include <vector>
#include <cstdlib>
using namespace std;
inline void apply(double* x,double *y){
 for(int j=0;j<25;j++){int a=j/5,z=j%5;
 y[j]=(4*x[j]-x[(j+5)%25]-x[(j+20)%25]-x[5*a+(z+a)%5]-x[5*a+(z+5-a)%5])/16;
 }}
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=atof(argv[2]),scale=atof(argv[3]),q=atof(argv[4]),cut=atof(argv[5]);
 int ell=argc>6?atoi(argv[6]):2; double avg=1./(2*ell+1);
 int N=lround(1160/h),L=(N+2)*25,nt=lround(1100/dt);
 vector<double> now(3*L),old(3*L),wave(N+2),back(N+2);
 if(fread(now.data(),8,L,stdin)!=L||fread(old.data(),8,L,stdin)!=L)return 1;
 for(int n=0;n<=nt;n++){
  if(q==0&&fread(wave.data(),8,N+2,stdin)!=N+2)return 2;
  if(argc>7&&fread(back.data(),8,N+2,stdin)!=N+2)return 3;
  if(n%lround(1/dt)==0){
   double y[10];
   for(int j=0;j<10;j++){int k=(j/5)*2*L+j%5;
    y[j]=(1.5*now[25+k]-.3*now[50+k]+now[75+k]/30)/h;}
   fwrite(y,8,10,stdout);
   if(argc>8)for(int ir=20;ir<=60;ir+=20)for(int sector=0;sector<2;sector++){
     fwrite(&now[sector*L+25*lround(ir/h)],8,5,stdout);
   }
  }
  for(int i=1;i<N;i++){
   double r=i*h,tw=(q==0?wave[i]:q*r*r);
   if(r>cut)tw*=exp(-pow((r-cut)/20,2));
   double a[25],b[25],c[25],u[25],v[25],w[25],U[25],V[25],W[25];
   int k=i*25;
   for(int j=0;j<25;j++){
    double x=a[j]=now[k+j]/r+scale+back[i];
    double y=b[j]=now[k+j+L]/r+tw;
    double z=c[j]=now[k+j+2*L]/r;
    u[j]=x*x;v[j]=2*x*y;w[j]=2*x*z+y*y*avg;
   }
   apply(u,U);apply(v,V);apply(w,W);
   for(int j=0;j<25;j++){
    double g[3]={a[j]*U[j],b[j]*U[j]+a[j]*V[j],c[j]*U[j]+b[j]*V[j]*avg+a[j]*W[j]};
    for(int mode=0;mode<3;mode++){
     int m=k+j+mode*L;
     double l=i>1?now[m-50]:-now[m];
     double acc=(-l+16*(now[m-25]+now[m+25])-30*now[m]-now[m+50])/(12*h*h)-r*g[mode]-(mode==1?ell*(ell+1)*now[m]/(r*r):0.);
     old[m]=n?2*now[m]-old[m]+dt*dt*acc:now[m]+dt*old[m]+.5*dt*dt*acc;
    }
   }
  }
  swap(now,old);
 }
}
