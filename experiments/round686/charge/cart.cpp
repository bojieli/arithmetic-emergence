#include <algorithm>
#include <cmath>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <chrono>
using namespace std;
#ifndef SCALAR
constexpr int C=125;
#else
constexpr int C=1;
#endif
int main(int argc,char **av){
 if(argc<9)return 1;
 int N=atoi(av[1]),n=N+1,n2=n*n,D=n*n2;
 double h=atof(av[2]),dt=atof(av[3]),T=atof(av[4]),stretch=atof(av[5]),layer=atof(av[6]),drag=atof(av[7]);int bc=atoi(av[8]);bool linear=argc>9&&atoi(av[9]);
 if(layer<160||N*h<=160+2*h||linear||C!=125)return 3;
 if(N<5||h<=0||dt<=0||T<0||stretch<=0||layer>=N*h||layer<=100||N*h<=100+2*h||drag<0||N>252||round(.25/dt)<1||fabs(round(.25/dt)*dt-.25)>1e-8)return 3;
 int ids[125][5];double seed[2][2][125];
 FILE *file=fopen("init.bin","rb");if(!file||fread(ids,sizeof(ids),1,file)!=1||fread(seed,sizeof(seed),1,file)!=1)return 2;
 vector<double> a((size_t)D*C),b(a.size()),g(D),wt(D),rr(D),ell(D),src(D),mask(D),inv(D),lamb(D);
 auto time0=chrono::steady_clock::now();
 auto pos=[&](int i,int j,int k){return i*n2+j*n+k;};
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int k=0;k<n;k++){
  int p=pos(i,j,k);
  double x=i*h,y=j*h,z=k*h,r=sqrt(x*x+y*y+z*z),e=x*x/pow(stretch,2)+y*y*pow(stretch,2)+z*z;
  rr[p]=r;wt[p]=(i&&i<N?2:1)*(j&&j<N?2:1)*(k&&k<N?2:1)*h*h*h;
  ell[p]=(x*x-y*y);src[p]=-exp(-r*r/(2*35.*35.))/(35.*35.);
  double f1=exp(-e/(2*70.*70.)),f2=exp(-r*r/288.);
  for(int c=0;c<C;c++){
   if(C==1)continue;
   a[c*D+p]=seed[0][0][c]*f1+seed[1][0][c]*f2;
   b[c*D+p]=seed[0][1][c]*f1+seed[1][1][c]*f2;
  }
  int nb=(i==N)+(j==N)+(k==N);
  double eta=bc?2.*nb*N/max(r,1.):0;
  double sponge=drag*pow(max(0.,(max({x,y,z})-layer)/(N*h-layer)),3);
  g[p]=sponge+eta;mask[p]=eta/max(r,1.);
  inv[p]=1/(1+.5*dt*g[p]);lamb[p]=1-.5*dt*g[p];
 }
 double ih=1/(12*h*h);
 auto stencil=[&](const double* f,int i,int j,int k){
  auto line=[&](int p,int m){
   if(p==N)return 24*(f[-m]-f[0]);
   if(p==N-1)return 12*(f[-m]+f[m]-2*f[0]);
   return 16*(f[m]+f[(p==0?1:-1)*m])-f[2*m]-f[(p==0?2:p==1?0:-2)*m]-30*f[0];
  };
  return ih*(line(i,n2)+line(j,n)+line(k,1));
 };
 int every=round(.25/dt);
 for(int it=0;it<=round(T/dt);it++){
  double val[22]={};double E50=0,E100=0,Eall=0,quad=0,rad=0,mu=0,mu100=0,am=0;
  bool read=(it%every==0);
  #if 0
  #pragma omp parallel for schedule(static) reduction(+:E50,E100,Eall,quad,rad,mu,mu100,am)
  #endif
  for(int c=0;c<C;c++){
   const double* u=a.data()+D*c;
   double* old=b.data()+D*c;
   int zero[5]={};int *id=C==1?zero:ids[c];const double* t1=a.data()+D*id[1],*t2=a.data()+D*id[2],*t3=a.data()+D*id[3],*t4=a.data()+D*id[4];
   auto sq=[&](double x){return x*(linear?2:2+x);};
   auto one=[&](int i,int j,int k,int p,double lap){
     double x=u[p],m=0;
     if(C>1)m=.125*(4*sq(x)-sq(t1[p])-sq(t2[p])-sq(t3[p])-sq(t4[p]));
     double f=lap-mask[p]*x+(C==1?src[p]:-.5*(linear?1:1+x)*m);
     if(read){
      double v=it?((x-old[p])/dt+.5*dt*f)*inv[p]:old[p];
      double dens=.5*v*v+sq(x)*m/8;
      
      if(rr[p]<160.){
       auto dv=[&](int z,int s){return z==0?0.:(8*(u[p+s]-u[p-s])+(z==1?x:u[p-2*s])-u[p+2*s])/(12*h);};
       double dx=dv(i,n2),dy=dv(j,n),dz=dv(k,1),R=rr[p];
       double dr=R?h*(i*dx+j*dy+k*dz)/R:0.;
       double kin=.5*v*v,pot=sq(x)*m/8,gg=.5*(dx*dx+dy*dy+dz*dz);
       double jac=wt[p]/C;
       double a0=fmin(1.,(160.-R)/80),b0=1-a0;
       double a2=a0*a0,b2=b0*b0,a4=a2*a2,b4=b2*b2;
       double chi=jac*a4*a0*(126+a0*(-420+a0*(540+a0*(-315+70*a0))));
       double w=jac*(630./80.)*a4*b4;
       val[8]+=chi*(kin+gg+pot);
       val[9]+=chi*.5*x*m;
       val[10]-=chi*v*(R*dr+x);
       val[11]+=w*(R*(dr*dr+kin-gg-pot)+x*dr);
       val[12]+=chi*v;
       val[13]+=w*dr;
       val[14]-=w*v*dr;
       val[15]-=w*x/(R?R:1.);
       val[16]+=w*v;
       val[17]+=chi*lap;
       val[18]+=chi*(x<=-1);
       val[20]+=.125*dt*dt*(chi-R*w)*f*f;
       val[21]+=.25*dt*dt*(chi-R*w)*f*v;
       val[19]+=w*(v+dr+x/(R?R:1.))*(v+dr+x/(R?R:1.));
      }

      if(rr[p]<=100.){
       auto grad=[&](int z,int s){return z==0?0.:(8*(u[p+s]-u[p-s])+(z==1?x:u[p-2*s])-u[p+2*s])/(12*h);};
       double gx=grad(i,n2),gy=grad(j,n),gz=grad(k,1);
       double de=wt[p]*(dens+.5*(gx*gx+gy*gy+gz*gz))/C;
       E100+=de;if(rr[p]<=50)E50+=de;
       quad+=de*ell[p];rad+=de*rr[p]*rr[p];
      }
      Eall+=wt[p]*(dens-.5*x*lap+.5*mask[p]*x*x)/C;
      if(!p){mu+=x/C;am+=x*x/C;}
      if(p==pos(round(100/h),0,0))mu100+=x/C;
     }
     old[p]=it?((2*x-lamb[p]*old[p]+dt*dt*f)*inv[p]):x+dt*(old[p]+.5*dt*(f-g[p]*old[p]));
   };
   for(int i=0;i<n;i++)for(int j=0;j<n;j++){
    int line=pos(i,j,0);
    if(read||i<2||j<2||i>=N-1||j>=N-1){
     for(int k=0;k<n;k++)one(i,j,k,line+k,stencil(u+line+k,i,j,k));
    }else{
     for(int k:{0,1,N-1,N})one(i,j,k,line+k,stencil(u+line+k,i,j,k));
     for(int p=line+2;p<line+N-1;p++){
      double lap=ih*(16*(u[p+1]+u[p-1]+u[p+n]+u[p-n]+u[p+n2]+u[p-n2])-u[p+2]-u[p-2]-u[p+2*n]-u[p-2*n]-u[p+2*n2]-u[p-2*n2]-90*u[p]);
      one(i,j,0,p,lap);
     }
    }
   }
  }
  if(read){printf("%.5g %.9g %.9g %.9g %.9g %.9g %.9g %.9g %.5g",it*dt,E50,E100,Eall,mu,mu100,quad/max(rad,1e-30),sqrt(max(0.,am-mu*mu)),chrono::duration<double>(chrono::steady_clock::now()-time0).count()); for(int ix=8;ix<22;ix++)printf(" %.14g",val[ix]);puts("");fflush(stdout);}
  a.swap(b);
 }
}
