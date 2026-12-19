#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <complex>
#include <algorithm>
using namespace std;
using Z=complex<double>;
constexpr double B=2*M_PI/5, a=.1;
#define CK(x) do{auto e=(x);if(e){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}}while(0)
__global__ void step(double *z,const double *x,int n,int m,double k,double g,double tt){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i>=n)return;
 int j=i/m, b=m==5?j%5:i/5%5,r=i%5,c=i-r;
 double u=x[i];
 double lap=x[(i+m)%n]+x[(i+n-m)%n]+x[c+(r+b)%5]+x[c+(r+5-b)%5]-4*u;
 if(m==25)lap+=x[i-5*b+5*((b+1)%5)]+x[i-5*b+5*((b+4)%5)]-2*u;
 z[i]=2*u-z[i]+tt*(k*lap+g*(x[(i+5*m)%n]+x[(i+n-5*m)%n]-2*u)-u+a*u*log(fmax(1e-100,u*u)));
}
double force(double u){return (-1.1+.1*log(max(1e-100,u*u)))*u;}
double osc(double t){
 double q=1,v=0;int n=1+abs(t)*256; double dt=t/n;
 for(int i=0;i<n;i++){
  double a1=force(q),v2=v+dt*a1/2,a2=force(q+dt*v/2),v3=v+dt*a2/2,a3=force(q+dt*v2/2),v4=v+dt*a3,a4=force(q+dt*v3);
  q+=dt*(v+2*v2+2*v3+v4)/6;v+=dt*(a1+2*a2+2*a3+a4)/6;
 }
 return q;
}
__global__ void diagnostic(const double *X,const double *Z0,const double *Y,double *E,double *W,int n,int m,double dt,double k,double g){
 int j=blockIdx.x*blockDim.x+threadIdx.x;
 if(j*m>=n)return;
     E[j]=W[j]=0;
     for(int b=0;b<m/5;b++){
      int p=j*m+5*b,u0=m==5?j%5:b;
      double q0=0,p0=0;
      for(int r=0;r<5;r++){int i=p+r;q0+=X[i]/5;p0+=(Y[i]-Z0[i])/(10*dt);}
      for(int r=0;r<5;r++){
       int i=p+r;double u=X[i],dp=(Y[i]-Z0[i])/(2*dt);
       auto sq=[](double x){return x*x;};
       E[j]+=dp*dp+u*u*(1.1-.1*log(fmax(1e-100,u*u)));
       W[j]+=sq(u-q0)+sq(dp-p0);
       for(int a=1;a>=-1;a-=2){
        E[j]+=.5*(k*(sq(u-X[(i+n+a*m)%n])+sq(u-X[p+(r+5+a*u0)%5]))+g*sq(u-X[(i+n+5*a*m)%n]));
        if(m==25)E[j]+=.5*k*sq(u-X[i+5*((b+5+a)%5-b)]);
       }
      }
     }
}
int main(){
 int m,S,d,L,T;double v,eps,peak;
 while(scanf("%d%d%d%d%d%lf%lf%lf",&m,&S,&d,&L,&T,&v,&eps,&peak)==8){
  double h=S?1./(5*S):1,k=S?.25:1,g=S*S,c=sqrt(k*h*h+25*g*h*h),dt=1./d,unused=0;
  int N=lround(L/h), n=N*m;
  double q[5]={1,1,1,1,1},lambda;
  for(int j=0;j<200;j++){
   double y[5];
   for(int i=0;i<5;i++)y[i]=(4+2*cos(B*i))*q[i]+q[(i+1)%5]+q[(i+4)%5];
   lambda=8-y[0];for(int i=0;i<5;i++)q[i]=y[i]/y[0];
  }
  vector<double> X(n),Z0(n),Y(n),E(N),W(N);
  int style=int(v/10); double K=v-style*10;
  for(int j=0;j<N;j++)for(int i=0;i<m;i++){
   double w=(j-N/2)*h,U=w/c,A=exp(-.05*U*U),p=B*(i%5);
   int b=m==5?j%5:i/5;
   double f=sqrt(1.1+k*lambda),z=eps*q[b],Q,P;
   if(style==0){Q=1+z*cos(p);P=-z*f*sin(p)+K*.1*U;}
   else if(style==1){Q=K*U+z*cos(p);P=-sqrt(1.2)-z*f*sin(p);}
   else{double angle=-K*U;Q=peak*cos(angle)+z*cos(p+angle);P=-peak*sqrt(1.1)*sin(angle)-z*f*sin(p+angle);}
   X[j*m+i]=A*Q;Z0[j*m+i]=A*P;
  }
  for(int i=0;i<n;i++){
   int j=i/m,b=m==5?j%5:i/5%5,r=i%5,l=i-r;
   double u=X[i],lap=X[(i+m)%n]+X[(i+n-m)%n]+X[l+(r+b)%5]+X[l+(r+5-b)%5]-4*u;
   if(m==25)lap+=X[i-5*b+5*((b+1)%5)]+X[i-5*b+5*((b+4)%5)]-2*u;
   double acc=k*lap+g*(X[(i+5*m)%n]+X[(i+n-5*m)%n]-2*u)-u+a*u*log(max(1e-100,u*u));
   Z0[i]=u-dt*Z0[i]+.5*dt*dt*acc;
  }
  double *x,*z,*tmp,*de,*dw;CK(cudaMalloc(&de,N*8));CK(cudaMalloc(&dw,N*8));
  CK(cudaMalloc(&x,n*8));CK(cudaMalloc(&z,n*8));CK(cudaMalloc(&tmp,n*8));
  CK(cudaMemcpy(x,X.data(),8*n,cudaMemcpyHostToDevice)); CK(cudaMemcpy(z,Z0.data(),8*n,cudaMemcpyHostToDevice));
  auto coord=[&](int j){return (j-N/2)*h;};
  vector<Z> phase(N);for(int j=0;j<N;j++)phase[j]=polar(1.,2*M_PI*coord(j)/L);
  for(int t=0;t<=T*d;t++){
   bool record=t%(d/5*2)==0;
   if(record)CK(cudaMemcpyAsync(tmp,z,n*8,cudaMemcpyDeviceToDevice));
   step<<<(n+255)/256,256>>>(z,x,n,m,k,g,dt*dt);
   if(record){
    diagnostic<<<(N+127)/128,128>>>(x,tmp,z,de,dw,n,m,dt,k,g);
    CK(cudaMemcpy(E.data(),de,N*8,cudaMemcpyDeviceToHost));
    CK(cudaMemcpy(W.data(),dw,N*8,cudaMemcpyDeviceToHost));
    Z ep{},wp{};double e=0,w=0;
    for(int j=0;j<N;j++){
     ep+=phase[j]*E[j];wp+=phase[j]*W[j];e+=E[j];w+=W[j];
    }
    double center=arg(ep)*L/(2*M_PI),tag=arg(wp)*L/(2*M_PI),ce=0,cw=0;
    for(int j=0;j<N;j++)if(abs(remainder(coord(j)-center,L))<=5){ce+=E[j];cw+=W[j];}
    double totalcenter=center,localE=0,localmoment=0,farE=0,farmoment=0;
    for(int j=0;j<N;j++){
     double r=remainder(coord(j)-totalcenter,L);
     if(abs(r)<=12){localE+=E[j];localmoment+=E[j]*r;}
     else{farE+=E[j];farmoment+=E[j]*r;}
    }
    center=remainder(totalcenter+localmoment/localE,L);
    double localW=0,localWM=0;
    for(int j=0;j<N;j++){
     double r=remainder(coord(j)-center,L);
     if(abs(r)<=12){localW+=W[j];localWM+=W[j]*r;}
    }
    ce=cw=0;
    for(int j=0;j<N;j++)if(abs(remainder(coord(j)-center,L))<=5){ce+=E[j];cw+=W[j];}
    Z C{},D{};int stride=m==5?5:1;
    double jf=(center/h+N/2)/stride;int j0=floor(jf);double f=jf-j0;
    for(int b=-1;b<3;b++){
     double coeff=1;for(int l=-1;l<3;l++)if(l!=b)coeff*=(f-l)/(b-l);
     int j=((j0+b)*stride+N)%N;
     CK(cudaMemcpy(X.data()+j*m,x+j*m,40,cudaMemcpyDeviceToHost));
     CK(cudaMemcpy(Y.data()+j*m,z+j*m,40,cudaMemcpyDeviceToHost));
     CK(cudaMemcpy(Z0.data()+j*m,tmp+j*m,40,cudaMemcpyDeviceToHost));
     for(int r=0;r<5;r++){
      int i=j*m+r;
      C+=Z(X[i],-(Y[i]-Z0[i])/(2*dt*sqrt(1.1)))*(coeff/5);
      D+=polar(1.,-B*r)*(coeff*X[i]/(2.5*eps));
     }
    }
    printf("%d %d %d %d %d %.9g %.9g %.2f %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g\n",m,S,d,L,T,v,eps,t*dt,center,remainder(tag-center,L),ce/e,cw/w,arg(C),arg(D),abs(C),abs(D),e,w,abs(ep)/e,abs(wp)/w,totalcenter,localE,farE,farmoment/fmax(farE,1e-100),peak,localWM/localW,localW/w);
   }
   swap(x,z);
  }
  fflush(stdout);fprintf(stderr,"done %d %d %d %d %d %g %g\n",m,S,d,L,T,v,eps);
  CK(cudaFree(x));CK(cudaFree(z));CK(cudaFree(tmp));CK(cudaFree(de));CK(cudaFree(dw));
 }
}
