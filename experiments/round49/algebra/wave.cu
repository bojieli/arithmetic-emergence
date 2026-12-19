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
__host__ __device__ int twist(int x,int kind){
 return kind==0 ? 0 : kind==2 ? x%2 : kind==1 ? x%5 : (5-x%5)%5;
}
__host__ __device__ int word(int x,int a,int b,int m,int kind){
 int r=0;
 for(int leg=0;leg<4;leg++){
    int n=leg==0?a:leg==1?b:leg==2?-a:-b;
    for(int i=0;i<abs(n);i++){
       int d=n>0?1:-1;
       if(!(leg%2))x=(x+d+m)%m;
       if(leg%2)r=(r+5+d*twist(x,kind))%5;
    }
 }
 return r;
}
struct Row{double val[10];};
__device__ void links(int i,int m,int n,int kind,int*a){
 int r=i%P,j=i/P,x=j%m,y=j/m%m,w=j/(m*m),A=P*m,B=m*A,t=twist(x,kind);
 a[0]=i+(x==m-1?P-A:P);a[1]=i+(x?-P:A-P);
 a[2]=i+(y==m-1?A-B:A)+(r+t)%P-r;
 a[3]=i+(y?-A:B-A)+(r+P-t)%P-r;
 a[4]=i+(w==n-1?B*(1-n):B);a[5]=i+(w?-B:(n-1)*B);
}
__global__ void advance(double* u,double* p,double* f,int m,int n,int s,double dt,int kind){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i>=m*m*n*P)return;
 int a[6];links(i,m,n,kind,a);
 double x=u[i],v=0;
 for(int j=0;j<6;j++)v+=u[a[j]];
 v+=(s*s-1)*(u[a[4]]+u[a[5]]-2*x);
 f[i]=2*x-p[i]+dt*dt*(v+(-7+.1*log(fmax(x*x,1e-100)))*x);
}
__device__ double sq(double x){return x*x;}
__global__ void observe(double *u,double*p,double*f,double*U,double*Q,double*F,int m,int n,int s,double dt,int kind,Row* rows){
 int k=blockIdx.x,t=threadIdx.x;
 __shared__ double L[10][256];
 double stats[10]={};
 for(int q=t;q<m*m;q+=256){
  int x=q%m,y=q/m,h=word(x,1,1,m,kind);
  if(x>m/2)x-=m;if(y>m/2)y-=m;
  double e=0,E=0,T=0,mu=0,mv=0,d0=0,d1=0,mean=0,vel=0;
  for(int r=0;r<P;r++){
   int i=(k*m*m+q)*P+r,a[6];links(i,m,n,kind,a);
   int c=i+(r+P-h)%P-r;
   double z=u[i],v=(f[i]-p[i])/(2*dt),Z=U[i],V=(F[i]-Q[i])/(2*dt);
   d0+=sq(z-Z)+sq(v-V); d1+=sq(u[c]-Z)+sq((f[c]-p[c])/(2*dt)-V);
   mu+=z;mv+=v;T+=z*z+v*v;mean+=Z-z;vel+=V-v;
   e+=v*v+z*z*(1.1-.1*log(fmax(z*z,1e-100)));
   E+=V*V+Z*Z*(1.1-.1*log(fmax(Z*Z,1e-100)));
   for(int l=0;l<6;l++){double H=.5*(l<4?1:s*s);e+=H*sq(u[a[l]]-z);E+=H*sq(U[a[l]]-Z);}
  }
  double tag=T-(mu*mu+mv*mv)/P;
  stats[0]+=e; stats[1]+=E;stats[2]+=tag;stats[3]+=d0;stats[4]+=d1;
  stats[5]+=(mean*mean+vel*vel)/P;
  if(x*x+y*y<=25){stats[6]+=tag;stats[7]+=d0;stats[8]+=d1;stats[9]+=e;}
 }
 for(int i=0;i<10;i++)L[i][t]=stats[i];
 for(int j=128;j;j/=2){__syncthreads();if(t<j)for(int i=0;i<10;i++)L[i][t]+=L[i][t+j];}
 if(!t)for(int i=0;i<10;i++)rows[k].val[i]=L[i][0]/(s*P);
}
void test(int kind,int a,int b,double v,double ratio,int d){
 constexpr int m=20,length=241,s=4,duration=1200,n=length*s,N=P*m*m*n;
 double dt=1./d,B=2*acos(-1.)/5,g=1/sqrt(1-v*v),beta=hypot(.1,B/2),F=sqrt(1+2*beta+.1);
 double *u[2],*p[2],*f[2];
 Row* rows;CK(cudaMalloc(&rows,n*sizeof(Row)));
 vector<Row> buf(n); vector<double> init(N);
 for(int l=0;l<2;l++){
  CK(cudaMalloc(&u[l],N*8));CK(cudaMalloc(&p[l],N*8));CK(cudaMalloc(&f[l],N*8));
  for(int frame=0;frame<2;frame++){
   double t=-dt*frame;
   for(int k=0;k<n;k++){
     double w=remainder(k,n)/s,W=g*(w-v*t),T=g*(t-v*w),q=osc(T);
     for(int j=0;j<m*m;j++){
       double x=remainder(j%m,m),y=remainder(j/m,m),R=x*x+y*y;
       int shift=l?word(j%m,a,b,m,kind):0;
       for(int r=0;r<P;r++)
         init[(k*m*m+j)*P+(r+shift)%P]=exp(-.05*(R+W*W))*q+.01*(l?ratio:1)*exp(-.5*(beta*R+.1*W*W))*cos(B*r+F*T-.5*B*x*y);
     }
   }
   CK(cudaMemcpy(frame?p[l]:u[l],init.data(),8*N,cudaMemcpyHostToDevice));
  }
 }
 for(int t=0;t<=d*duration;t++){
    for(int l=0;l<2;l++)advance<<<(N+255)/256,256>>>(u[l],p[l],f[l],m,n,s,dt,kind);
    if(t%(120*d)==0){
       observe<<<n,256>>>(u[0],p[0],f[0],u[1],p[1],f[1],m,n,s,dt,kind,rows);
       CK(cudaGetLastError());CK(cudaMemcpy(buf.data(),rows,n*sizeof(Row),cudaMemcpyDeviceToHost));
       double sum[10]={};C ph=0;
       for(int k=0;k<n;k++)ph+=polar(1.,5*B*k/n)*buf[k].val[0];
       double center=n*arg(ph)/(5*B);
       for(int k=0;k<n;k++)for(int j=0;j<10;j++)if(j<6||abs(remainder(k-center,n))<=5*s)sum[j]+=buf[k].val[j];
       printf("%d %d %d %.6f %.9g %d %d %.17g",kind,a,b,v,ratio,d,t/d,center/s);
       for(double z:sum){if(!isfinite(z))exit(4);printf(" %.17g",z);}
       printf("\n");
    }
    for(int l=0;l<2;l++){double* tmp=p[l];p[l]=u[l];u[l]=f[l];f[l]=tmp;}
 }
 for(int l=0;l<2;l++){CK(cudaFree(p[l]));CK(cudaFree(u[l]));CK(cudaFree(f[l]));} CK(cudaFree(rows));
 fflush(stdout);
 fprintf(stderr,"done twist=%d a=%d b=%d v=%.2f ratio=%.3g d=%d\n",kind,a,b,v,ratio,d);
}
int main(){
 int count;CK(cudaGetDeviceCount(&count));if(count!=1)return 3;
 int kind,a,b,d;double v,ratio;
 while(cin>>kind>>a>>b>>v>>ratio>>d)test(kind,a,b,v,ratio,d);
}
