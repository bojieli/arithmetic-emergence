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
constexpr int P=5;
constexpr double B=1.2566370614359172;
constexpr int Y=120;
__host__ __device__ int word(int x,int a,int b,int M,bool flat){
 int z=0;
 for(int leg=0;leg<4;leg++){
    int n=leg==0?a:leg==1?b:leg==2?-a:-b;
    for(int i=0;i<abs(n);i++){
       int d=n>0?1:-1;
       if(!(leg%2))x=(x+d+M)%M;
       else if(!flat)z=(z+P+d*(x%P))%P;
    }
 }
 return z;
}
struct Model{
 int M,N,axis,stride,flat,unit,inverse;
 double h,c2,v,dt,g,eps,F,K,G[5];
};
struct Row{double val[11];};
__device__ inline double sq(double x){return x*x;}
__device__ inline int delta(int x,int M,int k){
 return x+k>=M?k-M:x+k<0?k+M:k;
}
__device__ inline int coord(int x,int M){return x>M/2?x-M:x;}
__global__ void init(double *u,double* U,Model m,int a,int b,double t,double* Q){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i>=m.N)return;
 int z=i%P,j=i/P,x=j%m.M,y=j/m.M%Y,w=j/(m.M*Y),l=m.axis?w:x;
 double X=m.h*coord(x,m.M),yy=m.h*coord(y,Y),W=m.h*coord(w,m.M),q=m.axis?W:X;
 double R2=X*X+yy*yy+W*W-q*q+sq(m.g*(q-m.v*t)),T=m.g*(t-m.v*q/m.c2);
 double val=exp(-.05*R2/m.c2)*(Q[l]+m.eps*m.G[x%P]*cos(B*z+m.F*T));
 int h=word(x,a,b,m.M,m.flat);
 u[i]=val; U[i-z+(z+h)%P]=val;
}
__device__ inline void edges(int i,int a[6],int k,Model m){
 int z=i%P,j=i/P,x=j%m.M,y=j/m.M%Y,w=j/(m.M*Y),r=m.flat?0:(k*x)%P;
 a[0]=i+P*delta(x,m.M,k);a[1]=i+P*delta(x,m.M,-k);
 a[2]=i+P*m.M*delta(y,Y,k)+(z+r)%P-z;
 a[3]=i+P*m.M*delta(y,Y,-k)+(z+P-r)%P-z;
 a[4]=i+P*m.M*Y*delta(w,m.M,k);a[5]=i+P*m.M*Y*delta(w,m.M,-k);
}
__global__ void advance(double*u,double*p,double*f,Model m){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=m.N)return;
 double x=u[i],lap=0;
 int a[6];edges(i,a,m.stride,m);
 for(int j=0;j<6;j++)lap+=u[a[j]]-x;
 if(m.K){
    edges(i,a,1,m);
    for(int j=0;j<6;j++)lap+=m.K*(u[a[j]]-x);
 }
 f[i]=2*x-p[i]+m.dt*m.dt*(lap+(-1+.1*log(fmax(x*x,1e-100)))*x);
}
__global__ void observe(double *u,double*p,double*f,double*U,double*Q,double*F,Model m,double t,Row* rows){
 int k=blockIdx.x,tid=threadIdx.x;
 __shared__ double L[11][256];
 double stats[11]={};
 for(int j=tid;j<m.M*Y;j+=256){
  int x=m.axis?j%m.M:k,y=j/m.M,w=m.axis?k:j%m.M;
  int base=((w*Y+y)*m.M+x)*P;
  double e=0,tag=0,mu=0,mv=0,d0=0,d1=0,mean=0,vel=0;
  for(int r=0;r<P;r++){
   int i=base+r,c=base+(r+P-m.unit)%P;
   double z=u[i],v=(f[i]-p[i])/(2*m.dt),Z=U[i],V=(F[i]-Q[i])/(2*m.dt);
   d0+=sq(z-Z)+sq(v-V); d1+=sq(u[c]-Z)+sq((f[c]-p[c])/(2*m.dt)-V);
   mu+=z;mv+=v;mean+=Z-z;vel+=V-v;
   e+=v*v+z*z*(1.1-.1*log(fmax(z*z,1e-100)));
   int a[6];edges(i,a,m.stride,m);
   for(int l=0;l<6;l++)e+=.5*sq(u[a[l]]-z);
   if(m.K){
      edges(i,a,1,m);
      for(int l=0;l<6;l++)e+=.5*m.K*sq(u[a[l]]-z);
   }
  }
  for(int r=0;r<P;r++){
    int i=base+r;
    tag+=sq(u[i]-mu/P)+sq((f[i]-p[i])/(2*m.dt)-mv/P);
  }
  stats[0]+=e;stats[1]+=tag;stats[2]+=d0;stats[3]+=d1;
  stats[4]+=(mean*mean+vel*vel)/P;
  double dist2=sq(m.h*coord(j%m.M,m.M))+sq(m.h*coord(y,Y))+sq(remainder(m.h*k-m.v*t,m.h*m.M));
  if(dist2<=36){stats[5]+=tag;stats[6]+=d0;stats[7]+=d1;stats[8]+=e;}
  double centered=sq(m.h*coord(j%m.M,m.M))+sq(m.h*coord(y,Y))+sq(m.h*coord(k,m.M));
  if(centered<=36){stats[9]+=tag;stats[10]+=e;}
 }
 for(int i=0;i<11;i++)L[i][tid]=stats[i];
 for(int j=128;j;j/=2){__syncthreads();if(tid<j)for(int i=0;i<11;i++)L[i][tid]+=L[i][tid+j];}
 if(!tid)for(int i=0;i<11;i++)rows[k].val[i]=L[i][0]*m.h*m.h*m.h/P;
}
void test(int kind,int axis,int M,int a,int b,int duration,int inverse,double v,double eps,double lambda,array<double,5>G){
 Model m;
 m.M=M;m.N=P*M*M*Y;m.h=.2;m.v=v;m.dt=1./inverse;m.eps=eps;m.inverse=inverse;
 m.axis=axis;m.stride=kind==2?4:5;m.flat=kind==3;m.K=kind==1?0:.25;
 m.c2=.04*(m.stride*m.stride+m.K);m.g=1/sqrt(1-v*v/m.c2);
 m.F=sqrt(1.3+(m.flat?0:(m.K+(m.stride==4))*lambda));
 for(int j=0;j<5;j++)m.G[j]=m.flat?1:G[j];
 m.unit=word(0,1,1,M,m.flat);
 for(int x=0;x<M;x++){int h=word(x,a,b,M,m.flat);if(h<0||h>=5||h!=word(0,a,b,M,m.flat))exit(5);}
 int N=m.N;
 double *u[2],*p[2],*f[2],*Q;
 Row* rows;CK(cudaMalloc(&rows,M*sizeof(Row)));CK(cudaMalloc(&Q,M*8));
 vector<Row> buf(M);vector<double> q(M);
 for(int l=0;l<2;l++){
  CK(cudaMalloc(&u[l],N*8));CK(cudaMalloc(&p[l],N*8));CK(cudaMalloc(&f[l],N*8));
 }
 for(int frame=0;frame<2;frame++){
   double t=-m.dt*frame;
   for(int k=0;k<M;k++){
     double pos=m.h*(k>M/2?k-M:k);
     q[k]=osc(m.g*(t-v*pos/m.c2));
   }
   CK(cudaMemcpy(Q,q.data(),M*8,cudaMemcpyHostToDevice));
   init<<<(N+255)/256,256>>>(frame?p[0]:u[0],frame?p[1]:u[1],m,a,b,t,Q);
 }
 for(int t=0;t<=inverse*duration;t++){
    for(int l=0;l<2;l++)advance<<<(N+255)/256,256>>>(u[l],p[l],f[l],m);
    if(t%(10*inverse)==0){
       observe<<<M,256>>>(u[0],p[0],f[0],u[1],p[1],f[1],m,t*m.dt,rows);
       CK(cudaGetLastError());CK(cudaMemcpy(buf.data(),rows,M*sizeof(Row),cudaMemcpyDeviceToHost));
       double sum[11]={};C energy=0,tag=0;
       for(int k=0;k<M;k++){
          C phase=polar(1.,2*acos(-1.)*k/M);
          energy+=phase*buf[k].val[0];tag+=phase*buf[k].val[1];
          for(int j=0;j<11;j++)sum[j]+=buf[k].val[j];
       }
       printf("%d %d %d %d %d %d %d %.9g %.9g %d",kind,axis,M,a,b,duration,inverse,v,eps,t/inverse);
       for(double z:sum){if(!isfinite(z))exit(4);printf(" %.17g",z);}
       printf(" %.17g %.17g %.17g %.17g\n",energy.real(),energy.imag(),tag.real(),tag.imag());
    }
    for(int l=0;l<2;l++){double* tmp=p[l];p[l]=u[l];u[l]=f[l];f[l]=tmp;}
 }
 for(int l=0;l<2;l++){CK(cudaFree(p[l]));CK(cudaFree(u[l]));CK(cudaFree(f[l]));}
 CK(cudaFree(rows));CK(cudaFree(Q));fflush(stdout);
 fprintf(stderr,"done kind=%d axis=%d a=%d b=%d\n",kind,axis,a,b);
}
int main(){
 int count;CK(cudaGetDeviceCount(&count));if(count!=1)return 3;
 int kind,axis,M,a,b,duration,inverse;double v,eps,lambda;array<double,5>G;
 while(cin>>kind>>axis>>M>>a>>b>>duration>>inverse>>v>>eps>>lambda){
   for(double& g:G)cin>>g;
   test(kind,axis,M,a,b,duration,inverse,v,eps,lambda,G);
 }
}
