#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <cstdio>
#include <vector>
#include <chrono>
using namespace std;
constexpr int C=125;
int main(int argc,char**argv){
 if(argc<7)return 1;
 const double pi=acos(-1.),h=atof(argv[1]),dt=atof(argv[2]),T=atof(argv[3]),R=atof(argv[4]),phase=atof(argv[6]);
 int mode=atoi(argv[5]),N=round(R/h),n=N+1;
 if(h<=0||dt<=0||R<=400||dt/h>.6||dt>.5||mode<0||mode>3)return 1;
 const double onset=argc>7?atof(argv[7]):R/2;
 const int M=mode==1?N+max(200,(int)ceil((T*.56+120)/h)):N+4;
 int ids[C][5];double seed[2][2][C];
 FILE *f=fopen("../../round675/open/init.bin","rb");if(!f||fread(ids,sizeof(ids),1,f)!=1||fread(seed,sizeof(seed),1,f)!=1)return 2;
 const int stride=N+4;
 vector<double>a(stride*C),b(stride*C),q(stride*C),sig(n),inv(n),ir(n),mean(n),old(n),corr(n),ext(M+4),prev(M+4);
 double t0=0;
 auto clock0=chrono::steady_clock::now();
 const int lo=onset/h;
 for(int i=1;i<n;i++){
   double r=i*h;
   sig[i]=.25*dt*pow(max(0.,(r-onset)/(R-onset)),3);
   inv[i]=1/(1+sig[i]);ir[i]=1/r;
   for(int c=0;c<C;c++){
    int j=c*stride+i;
    double u=r*(seed[0][0][c]*exp(-r*r/9800)+seed[1][0][c]*exp(-r*r/288));
    double p=r*(seed[0][1][c]*exp(-r*r/9800)+seed[1][1][c]*exp(-r*r/288));
    double th=phase*r*r/140;
    a[j]=u*cos(th)-p/.41562694*sin(th);
    b[j]=p*cos(th)+.41562694*u*sin(th);
   }
 }
 const double ih=1/(12*h*h),d2=dt*dt;
 int every=round(.5/dt),late=round(10/dt);
 printf("t R E S Q A e50 e100 e150 mu tCPU\n");
 for(int it=0;it<=round(T/dt);it++){
  bool read=it%(it*dt<=1500?every:late)==0;
  double z[3][4]={},ap[3]={},mu=0;
  if(mode){
   fill(mean.begin()+lo-1,mean.end(),0.);
   fill(old.begin()+lo,old.end(),0.);
  }
  for(int c=0;c<C;c++){
   double *x=&a[c*stride],*y=&b[c*stride],*v=&q[c*stride];
   if(mode){
    for(int i=lo-1;i<n;i++)mean[i]+=x[i];
    for(int i=lo;i<n;i++)old[i]+=y[i];
   }
   for(int i=1;i<n;i++)v[i]=x[i]*(2+x[i]*ir[i]);
  }
  if(mode){
   for(int i=lo-1;i<n;i++)mean[i]/=C;
   for(int i=lo;i<n;i++)old[i]/=C;
   if(mode==1){
    ext[N]=mean[N];ext[N-1]=mean[N-1];
    int stop=min(M,N+max(120,int((it*dt*1.1+120)/h)));
    for(int i=N+1;i<=stop;i++){
     double L=ih*(16*(ext[i+1]+ext[i-1])-ext[i-2]-ext[i+2]-30*ext[i]);
     prev[i]=it?2*ext[i]-prev[i]+d2*L:ext[i]+dt*prev[i]+.5*d2*L;
    }
   }
  }
  for(int c=0;c<C;c++){
   double *x=&a[c*stride],*y=&b[c*stride];
   x[N+1]=x[N];x[N+2]=x[N-1];
   if(mode==1){
    x[N+1]+=ext[N+1]-mean[N];
    x[N+2]+=ext[N+2]-mean[N-1];
   }
   int *id=ids[c];
   auto v=&q[c*stride],j1=&q[id[1]*stride],j2=&q[id[2]*stride],j3=&q[id[3]*stride],j4=&q[id[4]*stride];
   auto calc=[&](int i){
    double u=x[i],x2=i==1?-u:x[i-2];
    double g=.125*(4*v[i]-j1[i]-j2[i]-j3[i]-j4[i]);
    double acc=ih*(16*(x[i-1]+x[i+1])-30*u-x2-x[i+2])-.5*(1+u*ir[i])*g;
    if(read&&i*h<=200){
     double r=i*h,p=it?(u-y[i])/dt+.5*dt*acc:y[i],dr=(8*(x[i+1]-x[i-1])+x2-x[i+2])/(12*h)-u/r;
     double e=.5*(p*p+dr*dr)+v[i]*g/8;
     double W=4*pi*h/C;
     if(i==1)mu+=u/(C*h);
     for(int l=0;l<3;l++){
      double f=clamp((r-60*(l+1)+20)/40,0.,1.);
      double chi=.5*W*(1+cos(pi*f)),s=W*pi/80*sin(pi*f);
      z[l][0]+=chi*e;z[l][1]+=chi*.5*(r+u)*g;
      z[l][2]+=s*r*dr;z[l][3]-=s*u;
      if(r<=50*(l+1))ap[l]+=W*e;
     }
    }
    y[i]=it?(2*u-(1-sig[i])*y[i]+d2*acc)*inv[i]:u+dt*(y[i]+.5*dt*acc);
   };
   calc(1);
   for(int i=2;i<=N;i++)calc(i);
  }
  if(mode){
   fill(corr.begin()+lo,corr.end(),0.);
   for(int c=0;c<C;c++)for(int i=lo;i<n;i++)corr[i]+=b[c*stride+i];
   for(int i=lo;i<n;i++)corr[i]=it?sig[i]*(corr[i]/C-old[i]):0;
   if(mode==2){
    double heart=ih*(-mean[N-2]+16*mean[N-1]-30*mean[N]+16*mean[N]-mean[N-1]);
    double near=ih*(-mean[N-3]+16*mean[N-2]-30*mean[N-1]+16*mean[N]-mean[N]);
    corr[N-1]+=(it?d2:.5*d2)*((mean[N-2]-2*mean[N-1]+mean[N])/(h*h)-near);
    double dL=2*(mean[N-1]-mean[N])/(h*h)-heart;
    double m=0;for(int c=0;c<C;c++)m+=b[c*stride+N]/C;
    corr[N]=it?(m+corr[N]+d2*dL+dt/h*old[N])/(1+dt/h)-m:.5*d2*(dL-2*old[N]/h);
   }
   for(int c=0;c<C;c++)for(int i=lo;i<n;i++)b[c*stride+i]+=corr[i];
   if(mode==1)ext.swap(prev);
  }
  if(read){
   t0=chrono::duration<double>(chrono::steady_clock::now()-clock0).count();
   for(int l=0;l<3;l++)printf("%.7g %d %.13g %.13g %.13g %.13g %.13g %.13g %.13g %.13g %.5g\n",it*dt,60*(l+1),z[l][0],z[l][1],z[l][2],z[l][3],ap[0],ap[1],ap[2],mu,t0);
   if(it%late==0)fflush(stdout);
  }
  a.swap(b);
 }
}
