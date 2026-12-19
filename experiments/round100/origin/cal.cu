#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
#define OK(x) do {auto e=(x);if(e){fprintf(stderr,"CUDA %s line %d\n",cudaGetErrorString(e),__LINE__);exit(2);}}while(0)
constexpr double A=84.79318771573914,h=.2,K=.20890894205034952,tau=6.283185307179586;
constexpr int M=BOX,D=M*M*5,T=256;
__device__ int wrap(int x,int n=M){return x<0?x+n:x>=n?x-n:x;}
__global__ void init(double*u,double*v,int N){
 int i=blockIdx.x*T+threadIdx.x;if(i>=N)return;
 int w=i/D,x=i/(5*M)%M,y=i/5%M;
 u[i]=v[i]=(x+y+w)%2?-A:A;
}
__global__ void inputs(double*u,int N,int a,int b,double amp,double phi,double psi,double mod){
 int i=blockIdx.x*T+threadIdx.x;if(i>=N)return;
 int w=i/D,x=i/(5*M)%M,y=i/5%M,z=i%5,P=N/D,L=P/5;
 double perturb=mod*sin(tau*w/P);
 if(x%5==a&&y==12)u[i]+=amp*cos(tau*((4*w+L*z)%P)/P+phi+perturb);
 const int delta[5]={10,6,2,-2,-6};
 if(b>=0&&y==12+delta[b])u[i]+=amp*cos(tau*((3*w+2*L*z)%P)/P+psi-perturb);
}
__global__ void step(const double*u,double*v,int N,int q,const double*rho,double s,double kappa,double movement){
 int i=blockIdx.x*T+threadIdx.x;if(i>=N)return;
 int w=i/D,x=i/(5*M)%M,y=i/5%M,z=i%5,P=N/D;
 double g=u[i],lap=0;
 // Opposite differences added before weighting to preserve inversion symmetry.
 double sides[2][6];
 #pragma unroll
 for(int r=-1;r<=1;r+=2){
   double *t=sides[(r+1)/2];
   t[0]=u[i+(5*M)*(wrap(x+r)-x)]-g;
   t[1]=u[i+5*(wrap(y+r)-y)+(z+5000+r*q*x)%5-z]-g;
   t[2]=u[i+D*(wrap(w+r,P)-w)]-g;
   t[3]=u[i+(5*M)*(wrap(x+5*r)-x)]-g;
   t[4]=u[i+5*(wrap(y+5*r)-y)]-g;
   t[5]=u[i+D*(wrap(w+5*r,P)-w)]-g;
 }
 #pragma unroll
 for(int j=0;j<6;j++)lap+=(j<3?kappa:1.)*(sides[0][j]+sides[1][j]);
 v[i]=2*g-v[i]+h*h*(lap+g*(.1*log(fmax(g*g,1e-100))-1)+s*((1-movement)*rho[i/5]+movement*rho[i/5+wrap(y-1)-y]));
}
constexpr int C=18;
__device__ double mean(const double*u,int o){
 double a=u[o];
 return a+.2*(((u[o+1]-a)+(u[o+2]-a))+((u[o+3]-a)+(u[o+4]-a)));
}
__global__ void collect(const double*u,double*buf,int P,int t){
 int j=blockIdx.x*T+threadIdx.x,B=P*M*6;if(j>=B)return;
 int w=j/(6*M),x=j/6%M;
 const int ylist[6]={7,11,13,17,8,16};int y=ylist[j%6],o=w*D+5*(x*M+y);
 int base=t==-2?0:t==2?40:1+13*(t+1);
 buf[base*B+j]=mean(u,o);
 if(t==-2||t==2)return;
 for(int a=0;a<4;a++){
   int r=a==0?1:a==1?-1:a==2?5:-5;
   buf[(base+1+3*a)*B+j]=mean(u,o+5*M*(wrap(x+r)-x));
   buf[(base+2+3*a)*B+j]=mean(u,o+5*r);
   buf[(base+3+3*a)*B+j]=mean(u,o+D*(wrap(w+r,P)-w));
 }
}
__device__ double force(double v){return v*(.1*log(fmax(v*v,1e-100))-1);}
__device__ double readval(double z,double scale){return scale?nearbyint(z*scale)/scale:z;}
__device__ void columns(const double*b,int B,int i,int t,double scale,double&u0,double&v0){
 int n=1+13*(t+1);
 double u=readval(b[n*B+i],scale),a=readval(b[(t==-1?0:n-13)*B+i],scale),c=readval(b[(t==1?40:n+13)*B+i],scale);
 double lap[2]={};
 for(int k=0;k<6;k++){
  int j=n+1+(k<3?k:k+3);
  lap[k/3]+=(readval(b[j*B+i],scale)-u)+(readval(b[(j+3)*B+i],scale)-u);
 }
 u0=(c-u)+(a-u)-h*h*(lap[1]+force(u));v0=h*h*lap[0];
}
__device__ double dot(const double*x,const double*y,int n,double*tmp){
 int k=threadIdx.x;
 double s=0;
 for(int j=k;j<n;j+=T)s+=x[j]*y[j];
 __syncthreads();tmp[k]=s;
 for(int r=T/2;r;r>>=1){
   __syncthreads();if(k<r)tmp[k]+=tmp[k+r];
 }
 __syncthreads();
 return tmp[0];
}
__device__ void sub(double*x,double v,const double*y,int n){
 for(int j=threadIdx.x;j<n;j+=T)x[j]-=v*y[j];
 __syncthreads();
}
__device__ double scaleof(int a){return a==0?0.:a==1?1e12:1e11;}
__global__ void fit(const double*b,int P,double*matrix,double*out){
 int m=blockIdx.x,k=threadIdx.x,B=6*M*P,n=2*(M/5)*(P/10);
 double scale=scaleof(m);
 double *u=matrix+6*n*m,*v=u+n,*s=v+n,*t=s+n,*w=t+n,*z=w+n;
 __shared__ double tmp[T];
 for(int j=k;j<n;j+=T){
   int i=6*(10*(j/(2*(M/5)))*M+5*((j/2)%(M/5)))+4+j%2;
   columns(b,B,i,0,scale,u[j],v[j]);columns(b,B,i,1,scale,s[j],t[j]);
   z[j]=t[j];w[j]=u[j];
 }
 __syncthreads();
 double v2=dot(v,v,n,tmp);
 sub(z,dot(z,v,n,tmp)/v2,v,n);
 double z2=dot(z,z,n,tmp);
 for(int l=0;l<2;l++){
   sub(w,dot(w,v,n,tmp)/v2,v,n);
   if(z2>1e-20)sub(w,dot(w,z,n,tmp)/z2,z,n);
 }
 double w2=dot(w,w,n,tmp);
 // Common preliminary gain removes a large contribution before the ratio.
 double g=dot(u,v,n,tmp)/v2;
 sub(s,g,t,n);sub(u,g,v,n);
 double r=1;
 if(w2>1e-20){
  double c=dot(w,s,n,tmp);double d=dot(w,u,n,tmp);r=c/d;
 }
 sub(t,r,v,n);sub(s,r,u,n);
 double t2=dot(t,t,n,tmp);
 double delta=t2>1e-20?dot(t,s,n,tmp)/t2:0;
 sub(s,delta,t,n);
 double err=sqrt(dot(s,s,n,tmp)/n);
 if(k==0){
    double*p=out+m*(P+5);
    p[0]=g+delta;p[1]=r;p[2]=err;p[3]=sqrt(w2/n);p[4]=sqrt(t2/n);
 }
}
__global__ void applyfit(const double*b,int P,double*out){
 __shared__ double tmp[T];
 int m=blockIdx.y,w=blockIdx.x,k=threadIdx.x,B=6*M*P;
 double scale=scaleof(m);
 double*row=out+m*(P+5);
 double val=0;
 for(int j=k;j<4*M;j+=T){
   int i=6*(w*M+j/4)+j%4;
   double u,v,s,t;columns(b,B,i,0,scale,u,v);columns(b,B,i,1,scale,s,t);
   double R=(s-row[0]*t)-row[1]*(u-row[0]*v);
   double S=readval(b[27*B+i],scale);
   val+=fabs(S)/35.20998364864988*R*(1-2.5*R/(h*h*S));
 }
 tmp[k]=val;
 for(int r=T/2;r;r>>=1){
   __syncthreads();if(k<r)tmp[k]+=tmp[k+r];
 }
 if(!k)row[5+w]=tmp[0];
}
int dist(int x,int y,int p){int d=(x-y+2*p)%p;return min(d,p-d);}
int main(int argc,char**argv){
 if(argc!=17||atoi(argv[1])!=M)return 2;
 int L=atoi(argv[2]),q=atoi(argv[3]),pre=atoi(argv[4]),P=5*L,N=D*P;
 double amp=atof(argv[9]),s=atof(argv[5]),slope=atof(argv[13]);
 int sx=atoi(argv[6]),sy=atoi(argv[7]),sw=atoi(argv[8]),shape=atoi(argv[14]);
 double *u,*v,*a,*b,*out,*rho,*buf;
 for(auto z:{&u,&v,&a,&b})OK(cudaMalloc(z,N*8ULL));
 OK(cudaMalloc(&out,36*3*(P+5)*8));OK(cudaMalloc(&rho,N/5*8));OK(cudaMalloc(&buf,41*P*M*6*8ULL));
 vector<double>r(N/5);double norm=0;
 for(int i=0;i<N/5;i++){
  int w=i/(M*M),x=i/M%M,y=i%M;
  for(int j=0;j<(shape==2?2:1);j++){
    double X=dist(x,sx-19*j,M),Y=dist(y,sy+7*j,M),W=dist(w,sw+23*j,P);
    if(shape==1){X*=1.5;Y*=.8;W*=1.25;}
    double r2=.04*(X*X+Y*Y+W*W);
    if(r2<=64)r[i]+=(j?.6:1.)*exp(-r2/(2*1.6*1.6));
  }
  norm+=.008*r[i];
 }
 for(double& z:r)z/=norm;
 OK(cudaMemcpy(rho,r.data(),N/5*8,cudaMemcpyHostToDevice));
 int grid=(N+T-1)/T,ap=(P*M*6+T-1)/T;
 init<<<grid,T>>>(a,b,N);
 auto advance=[&](double*&u,double*&v,int t){
   double ramp=t>=32?1.:.5-.5*cos(.5*tau*t/32);
   step<<<grid,T>>>(u,v,N,q,rho,s*ramp*(1+slope*max(-1,t-pre)),K*(1+atof(argv[15])),t==pre+1?atof(argv[16]):0);
   swap(u,v);
 };
 for(int t=0;t<pre;t++){
   if(t>=pre-2)collect<<<ap,T>>>(a,buf,P,t-pre);
   advance(a,b,t);
 }
 int cursor=0;double *matrix;OK(cudaMalloc(&matrix,18*2*(M/5)*(P/10)*8));
 for(int i=-1;i<=4;i++)for(int j=-1;j<=4;j++){
  OK(cudaMemcpy(u,a,N*8ULL,cudaMemcpyDeviceToDevice));
  OK(cudaMemcpy(v,b,N*8ULL,cudaMemcpyDeviceToDevice));
  inputs<<<grid,T>>>(u,N,i,j,amp,atof(argv[10]),atof(argv[11]),atof(argv[12]));
  for(int t=0;t<3;t++){
    collect<<<ap,T>>>(u,buf,P,t);
    if(t<2)advance(u,v,t+pre);
  }
  fit<<<3,T>>>(buf,P,matrix,out+cursor);
  applyfit<<<dim3(P,3),T>>>(buf,P,out+cursor);cursor+=3*(P+5);
 }
 vector<double> profiles(cursor);
 OK(cudaMemcpy(profiles.data(),out,cursor*8,cudaMemcpyDeviceToHost));
 fwrite(profiles.data(),sizeof(double),cursor,stdout);
}
