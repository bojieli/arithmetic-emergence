#include <cuda_runtime.h>
#include <cstdlib>
#include <cstdio>

#include <iostream>
#include <iomanip>
#include <vector>
#include <cmath>
#include <complex>
#include <array>
using namespace std;
using C=complex<double>;
double force(double x){return x==0?0:x*(.1*log(x*x)-1.3);}
double osc(double t){
    int n=ceil(abs(t)*256)+1;
    double h=t/n,a=1,b=0;
    for(int i=0;i<n;i++){
        double k=force(a),l=force(a+h*b/2),m=force(a+h*(b+h*k/2)/2),p=force(a+h*(b+h*l/2));
        a+=h*(b+h*(k+l+m)/6);
        b+=h*(k+2*l+2*m+p)/6;
    }return a;
}
#define CK(x) do{auto status=(x);if(status!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(status));exit(2);}}while(0)
struct Row{double val[9];};
template<int P> __device__ void links(int i,int m,int n,int* a){
 int r=i%P,j=i/P,x=j%m,y=j/m%m,w=j/(m*m),A=P*m,B=m*A;
 a[0]=i+(x==m-1?P-A:P);a[1]=i+(x?-P:A-P);
 a[2]=i+(y==m-1?A-B:A)+(r+x)%P-r;
 a[3]=i+(y?-A:B-A)+(r+m-x)%P-r;
 a[4]=i+(w==n-1?B*(1-n):B);a[5]=i+(w?-B:(n-1)*B);
}
template<int P> __global__ void advance(double* u,double* p,double* f,int m,int n,int s,double dt){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i>=m*m*n*P)return;
 int a[6];links<P>(i,m,n,a);
 double x=u[i],v=0;
 for(int j=0;j<6;j++)v+=u[a[j]];
 v+=(s*s-1)*(u[a[4]]+u[a[5]]-2*x);
 f[i]=2*x-p[i]+dt*dt*(v+(-7+.1*log(fmax(x*x,1e-100)))*x);
}
template<int P> __global__ void observe(double*u,double*p,double*f,int m,int n,int s,double dt,Row* rows,int side){
 int k=blockIdx.x,t=threadIdx.x;
 __shared__ double L[9][256];
 double stats[9]={};
 for(int q=t;q<m*m;q+=256){
  int x=q%m,y=q/m;
  if(x>m/2)x-=m;if(y>m/2)y-=m;
  double A[5]={},V[5]={},T=0,E=0;
  for(int r=0;r<P;r++){
    int i=(k*m*m+q)*P+r,a[6];links<P>(i,m,n,a);
    double z=u[i],v=(f[i]-p[i])/(2*dt);
    A[r%5]+=z;V[r%5]+=v;T+=z*z+v*v;
    E+=v*v+z*z*(1.1-.1*log(fmax(z*z,1e-100)));
    for(int l=0;l<6;l++){double h=u[a[l]]-z;E+=.5*(l<4?1:s*s)*h*h;}
  }
  double leak=0,mu=0,mv=0,f1=0,g1=0,h1=0,j1=0,f2=0,g2=0,h2=0,j2=0;
  for(int r=0;r<P;r++){
    int i=(k*m*m+q)*P+r;
    double z=u[i],v=(f[i]-p[i])/(2*dt);
    double dz=z-A[r%5]/(P/5),dv=v-V[r%5]/(P/5);
    leak+=dz*dz+dv*dv;mu+=z;mv+=v;
    double a=1.2566370614359172*(r%5),b=6.283185307179586*(r*side%P)/P;
    f1+=z*cos(a);g1+=z*sin(a);h1+=v*cos(a);j1+=v*sin(a);
    f2+=z*cos(b);g2+=z*sin(b);h2+=v*cos(b);j2+=v*sin(b);
  }
  double tag=T-(mu*mu+mv*mv)/P,main=2*(f1*f1+g1*g1+h1*h1+j1*j1)/P,seed=2*(f2*f2+g2*g2+h2*h2+j2*j2)/P;
  stats[0]+=E; stats[1]+=T;stats[2]+=tag;stats[3]+=main;stats[4]+=leak;stats[5]+=seed;
  if(x*x+y*y<=25){stats[6]+=tag;stats[7]+=leak;stats[8]+=main;}
 }
 for(int i=0;i<9;i++)L[i][t]=stats[i];
 for(int j=128;j;j/=2){__syncthreads();if(t<j)for(int i=0;i<9;i++)L[i][t]+=L[i][t+j];}
 if(!t)for(int i=0;i<9;i++)rows[k].val[i]=L[i][0]/(s*P);
}
template<int P> void test(int m,int length,int s,int duration,double v,double eps,int d,int side,double seed,int loose){
 int n=length*s,N=P*m*m*n;
 double dt=1./d,B=2*acos(-1.)/5,a=.1,g=1/sqrt(1-v*v),b=hypot(a,B/2),F=sqrt(1+2*b+a);
 double *u,*p,*f;
 CK(cudaMalloc(&u,N*8));CK(cudaMalloc(&p,N*8));CK(cudaMalloc(&f,N*8));
 Row* rows;CK(cudaMalloc(&rows,n*sizeof(Row)));
 vector<Row> buf(n);
 vector<double> init(N);
 for(int frame=0;frame<2;frame++){
   double t=-dt*frame;
   for(int k=0;k<n;k++){
     double w=remainder(k,n)/s,W=g*(w-v*t),T=g*(t-v*w),q=osc(T);
     for(int j=0;j<m*m;j++){
       double x=remainder(j%m,m),y=remainder(j/m,m),R=x*x+y*y;
       for(int r=0;r<P;r++)
         init[(k*m*m+j)*P+r]=exp(-.5*a*(R+W*W))*q+eps*exp(-.5*(b*R+a*W*W))*cos(B*(loose?r:r%5)+F*T-.5*B*x*y)+seed*exp(-.5*(b*R+a*W*W))*cos(2*acos(-1.)*(side*r%P)/P+F*T-.5*B*x*y);
     }
   }
   CK(cudaMemcpy(frame?p:u,init.data(),8*N,cudaMemcpyHostToDevice));
 }

 for(int t=0;t<=d*duration;t++){
    advance<P><<<(N+255)/256,256>>>(u,p,f,m,n,s,dt);
    if(t%(5*d)==0){
       observe<P><<<n,256>>>(u,p,f,m,n,s,dt,rows,side);
       CK(cudaGetLastError());CK(cudaMemcpy(buf.data(),rows,n*sizeof(Row),cudaMemcpyDeviceToHost));
       double sum[9]={};C ph=0;
       for(int k=0;k<n;k++){
        for(int j=0;j<9;j++)sum[j]+=buf[k].val[j];
        ph+=polar(1.,5*B*k/n)*buf[k].val[0];
       }
       double center=n*arg(ph)/(5*B),core=0,slab=0;
       for(int k=0;k<n;k++)if(abs(remainder(k-center,n))<=5*s){core+=buf[k].val[6];slab+=buf[k].val[2];}
       printf("%d %d %d %d %d %.6f %.9g %d %d %.12g %d %d",P,m,length,s,duration,v,eps,d,side,seed,loose,t/d);
       for(double z:sum){if(!isfinite(z))exit(4);printf(" %.17g",z);}
       printf(" %.17g %.17g %.17g\n",center/s,core,slab);
    }
    double* tmp=p;p=u;u=f;f=tmp;
 }
 CK(cudaFree(p));CK(cudaFree(u));CK(cudaFree(f));CK(cudaFree(rows));
 fflush(stdout);
 fprintf(stderr,"done P=%d v=%.2f seed=%.3g d=%d\n",P,v,seed,d);
}
int main(){
 int count;CK(cudaGetDeviceCount(&count));if(count!=1)return 3;
 int P,m,L,s,T,d,side,loose;double v,e,seed;
 while(cin>>P>>m>>L>>s>>T>>v>>e>>d>>side>>seed>>loose){
 if(m%P)return 2;
 #define DO(N) if(P==N)test<N>(m,L,s,T,v,e,d,side,seed,loose);
 DO(5) DO(10) DO(20)
 }
}
