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
#include <array>
using Q=array<double,25>;
Q add(Q x,Q y,double dt){
 for(int i=0;i<25;i++)x[i]+=dt*y[i];return x;
}
Q acc(Q u,double k){
 Q out;
 for(int j=0;j<5;j++)for(int r=0;r<5;r++){
  int i=j*5+r;
  out[i]=force(u[i])+k*(u[(i+5)%25]+u[(i+20)%25]+u[j*5+(r+j)%5]+u[j*5+(r+5-j)%5]-4*u[i]);
 }
 return out;
}
struct Boost{
 vector<Q> z[2];double k,step;
 Boost(double* q,double lambda,double eps,double k,double step):k(k),step(step){
  for(int s=0;s<2;s++){
   Q x,v;
   for(int i=0;i<25;i++){
    x[i]=1+eps*q[i/5]*cos(B*(i%5));
    v[i]=-eps*q[i/5]*sqrt(1.1+k*lambda)*sin(B*(i%5));
   }
   z[s].push_back(x);
   vel[s]=v;
  }
 }
 Q vel[2];
 Q get(double t){
  int s=t<0;double u=abs(t)/step;int j=floor(u);
  auto& data=z[s];double h=s?-step:step;
  while(int(data.size())<=j+1){
   Q x=data.back(),v=vel[s];
   Q k1=acc(x,k),v2=add(v,k1,h/2),k2=acc(add(x,v,h/2),k),v3=add(v,k2,h/2),k3=acc(add(x,v2,h/2),k),v4=add(v,k3,h),k4=acc(add(x,v3,h),k);
   for(int i=0;i<25;i++){
    x[i]+=h*(v[i]+2*v2[i]+2*v3[i]+v4[i])/6;v[i]+=h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6;
   }
   data.push_back(x);vel[s]=v;
  }
  Q val;
  for(int i=0;i<25;i++)val[i]=data[j][i]+(u-j)*(data[j+1][i]-data[j][i]);
  return val;
 }
};

int main(){
 int m,S,d,L,T;double v,eps;
 while(scanf("%d%d%d%d%d%lf%lf",&m,&S,&d,&L,&T,&v,&eps)==7){
  double h=S?1./(5*S):1,k=S?.25:1,g=S*S,c=sqrt(k*h*h+25*g*h*h),dt=1./d,G=1/sqrt(1-v*v/(c*c));
  int N=lround(L/h), n=N*m;
  double q[5]={1,1,1,1,1},lambda;
  for(int j=0;j<200;j++){
   double y[5];
   for(int i=0;i<5;i++)y[i]=(4+2*cos(B*i))*q[i]+q[(i+1)%5]+q[(i+4)%5];
   lambda=8-y[0];for(int i=0;i<5;i++)q[i]=y[i]/y[0];
  }
  Boost generator(q,lambda,eps,k,1./8192);vector<double> X(n),Z0(n),Y(n),E(N),W(N);
  for(int j=0;j<N;j++)for(int l=0;l<=1;l++){
   double w=(j-N/2)*h,t=-dt*l,U=G*(w-v*t)/c,J=G*(t-v*w/(c*c)),A=exp(-.05*U*U);
   Q sample=generator.get(J);for(int i=0;i<m;i++){
    int b=m==5?j%5:i/5;
    (l?Z0:X)[j*m+i]=A*sample[5*b+(i%5)];
   }
  }
  double *x,*z,*tmp;
  CK(cudaMalloc(&x,n*8));CK(cudaMalloc(&z,n*8));CK(cudaMalloc(&tmp,n*8));
  CK(cudaMemcpy(x,X.data(),8*n,cudaMemcpyHostToDevice)); CK(cudaMemcpy(z,Z0.data(),8*n,cudaMemcpyHostToDevice));
  auto coord=[&](int j){return (j-N/2)*h;};
  vector<Z> phase(N);for(int j=0;j<N;j++)phase[j]=polar(1.,2*M_PI*coord(j)/L);
  for(int t=0;t<=T*d;t++){
   bool record=t%(d/5*2)==0;
   if(record)CK(cudaMemcpyAsync(tmp,z,n*8,cudaMemcpyDeviceToDevice));
   step<<<(n+255)/256,256>>>(z,x,n,m,k,g,dt*dt);
   if(record){
    CK(cudaMemcpy(X.data(),x,n*8,cudaMemcpyDeviceToHost));
    CK(cudaMemcpy(Z0.data(),tmp,n*8,cudaMemcpyDeviceToHost));
    CK(cudaMemcpy(Y.data(),z,n*8,cudaMemcpyDeviceToHost));
    Z ep{},wp{};double e=0,w=0;
    for(int j=0;j<N;j++){
     E[j]=W[j]=0;
     for(int b=0;b<m/5;b++){
      int p=j*m+5*b,u0=m==5?j%5:b;
      double q0=0,p0=0;
      for(int r=0;r<5;r++){int i=p+r;q0+=X[i]/5;p0+=(Y[i]-Z0[i])/(10*dt);}
      for(int r=0;r<5;r++){
       int i=p+r;double u=X[i],dp=(Y[i]-Z0[i])/(2*dt);
       auto sq=[](double x){return x*x;};
       E[j]+=dp*dp+u*u*(1.1-.1*log(max(1e-100,u*u)));
       W[j]+=sq(u-q0)+sq(dp-p0);
       for(int a:{1,-1}){
        E[j]+=.5*(k*(sq(u-X[(i+n+a*m)%n])+sq(u-X[p+(r+5+a*u0)%5]))+g*sq(u-X[(i+n+5*a*m)%n]));
        if(m==25)E[j]+=.5*k*sq(u-X[i+5*((b+5+a)%5-b)]);
       }
      }
     }
     ep+=phase[j]*E[j];wp+=phase[j]*W[j];e+=E[j];w+=W[j];
    }
    double center=arg(ep)*L/(2*M_PI),tag=arg(wp)*L/(2*M_PI),ce=0,cw=0;
    for(int j=0;j<N;j++)if(abs(remainder(coord(j)-center,L))<=5){ce+=E[j];cw+=W[j];}
    Z C{},D{};int stride=m==5?5:1;
    double jf=(center/h+N/2)/stride;int j0=floor(jf);double f=jf-j0;
    for(int b=-1;b<3;b++){
     double coeff=1;for(int l=-1;l<3;l++)if(l!=b)coeff*=(f-l)/(b-l);
     int j=((j0+b)*stride+N)%N;
     for(int r=0;r<5;r++){
      int i=j*m+r;
      C+=Z(X[i],-(Y[i]-Z0[i])/(2*dt*sqrt(1.1)))*(coeff/5);
      D+=polar(1.,-B*r)*(coeff*X[i]/(2.5*eps));
     }
    }
    printf("%d %d %d %d %d %.9g %.9g %.2f %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g\n",m,S,d,L,T,v,eps,t*dt,center,remainder(tag-center,L),ce/e,cw/w,arg(C),arg(D),abs(C),abs(D),e,w,abs(ep)/e,abs(wp)/w);
   }
   swap(x,z);
  }
  fflush(stdout);fprintf(stderr,"done %d %d %d %d %d %g %g\n",m,S,d,L,T,v,eps);
  CK(cudaFree(x));CK(cudaFree(z));CK(cudaFree(tmp));
 }
}
