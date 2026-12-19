#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <array>
#include <cuda_runtime.h>
using namespace std;
#define CK(x) do{cudaError_t err=(x);if(err!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(err));exit(9);}}while(0)
constexpr double B=.95/4,A=4*B/(.3594356706798569*.3594356706798569);
struct Cell {double z[128],p[128],y,v,H,R,F,Hy;};
__constant__ double alpha;
__device__ inline double kinetic(const Cell &c){return 1+alpha*(c.H-1);}
__constant__ double m2[2][128];
__host__ __device__ inline void update(Cell &c){
 double b=1/(c.y*c.y+A);c.F=c.y*c.y*b;c.H=1+c.R*c.F;c.Hy=2*c.R*c.y*A*b*b;
}
__device__ double reduce(double q){
 __shared__ double s[4];int j=threadIdx.x;
 for(int b=16;b;b>>=1)q+=__shfl_down_sync(0xffffffff,q,b);
 if(!(j%32))s[j/32]=q;
 __syncthreads();
 double v=s[0]+s[1]+s[2]+s[3];__syncthreads();return v;
}
__global__ void drift(Cell *a,int N,double d){
 Cell &c=a[blockIdx.y*(N+1)+blockIdx.x+1];int j=threadIdx.x;
 double x=c.z[j]+d*c.p[j];c.z[j]=x;
 double r=reduce(m2[blockIdx.y/3][j]*x*x/B);
 if(!j){c.R=r;update(c);}
}
__global__ void shear(Cell *a,int N,double d){
 Cell &c=a[blockIdx.y*(N+1)+blockIdx.x+1];int j=threadIdx.x;
 __shared__ double factor;
 if(!j){
  double p=c.v;
  for(int k=0;k<4;k++)p=c.v+.25*d*alpha*c.Hy*(p/kinetic(c))*(p/kinetic(c));
  double y=c.y,v=p/kinetic(c),q=v*v*c.F;
  for(int k=0;k<4;k++){c.y=y+.5*d*(v+p/kinetic(c));update(c);}
  double u=p/kinetic(c);c.v=p+.25*d*alpha*c.Hy*u*u;
  factor=alpha*.5*d*(q+u*u*c.F)/B;
 }
 __syncthreads();c.p[j]+=factor*m2[blockIdx.y/3][j]*c.z[j];
}
__global__ void kick(Cell *a,int N,double h,double d){
 int i=blockIdx.y*(N+1)+blockIdx.x+1,j=threadIdx.x;
 Cell &c=a[i],&l=a[i-1],&r=a[i+1];
 double L=(c.y-l.y)/h,R=(r.y-c.y)/h;
 if(!j){
  c.v-=.25*d*B*c.Hy*(R*R+L*L);
  c.v+=d*B*((r.H+c.H)*R-(l.H+c.H)*L)/(2*h);
 }
 c.p[j]+=d*(B*(r.z[j]-2*c.z[j]+l.z[j])/(h*h)-.5*c.F*m2[blockIdx.y/3][j]*c.z[j]*(R*R+L*L));
}
__global__ void observe(Cell *a,int N,double h,double *out){
 if(threadIdx.x)return;
 Cell *b=a+blockIdx.x*(N+1);
 double *z=out+blockIdx.x*13;
 for(int k=0;k<4;k++){z[k]=b[1].z[k];z[k+4]=b[int(10/h)].z[k];}
 int j=1;while(j<N&&b[j].y<10)j++;
 if(j<2||j+1>=N){z[12]=NAN;return;}
 for(int k=8;k<13;k++)z[k]=0;
 for(int k=j-2;k<=j+1;k++){
  if(k>0&&b[k].y<=b[k-1].y){z[12]=NAN;return;}
  double w=1;
  for(int l=j-2;l<=j+1;l++)if(k!=l)w*=(10-b[l].y)/(b[k].y-b[l].y);
  z[12]+=w*k*h;
  for(int l=0;l<4;l++)z[8+l]+=w*b[k].z[l];
 }
}
__global__ void energy(Cell *a,int N,double h,double *out){
 int i=blockIdx.x,j=threadIdx.x;
 Cell &c=a[blockIdx.y*(N+1)+i],&r=a[blockIdx.y*(N+1)+i+1];
 double dz=(r.z[j]-c.z[j])/h;
 double w=reduce(.5*(B*dz*dz+c.p[j]*c.p[j]));
 if(j)return;
 double H=(c.H+r.H)/2,g=(r.y-c.y)/h-1/H;
 double U=w+.5*B*(1-1/H);
 double *v=out+blockIdx.y*7;
 atomicAdd(v,U+.5*c.v*c.v/kinetic(c)+.5*B*H*g*g);atomicAdd(v+1,U);
 if(i*h<24)atomicAdd(v+2,U);
 for(int k=0;k<4;k+=2){
  double q=c.z[k]*c.p[k+1]-c.z[k+1]*c.p[k];
  atomicAdd(v+3+k,q);if(i*h<24)atomicAdd(v+4+k,q);
 }
}
int main(int argc,char**argv){
 if(argc!=4)return 1;
 double h=atof(argv[1]),dt=atof(argv[2]);int seed=atoi(argv[3]);
 int flip=(seed/10)%10;double coefficient=seed%10;CK(cudaMemcpyToSymbol(alpha,&coefficient,sizeof(double)));seed/=100;
 int N=int(ceil((sqrt(B)*2400+120)/h));
 vector<Cell> a(6*(N+1));int end=lround(128/h);vector<array<double,5>> tab(end+1);
 double spectrum[2][128]={};FILE *f=fopen("spectrum.txt","r");if(!f)return 2;
 for(int k=0;k<124;k++)if(fscanf(f,"%lf",spectrum[0]+k)!=1)return 3;
 fclose(f);
 copy(spectrum[0],spectrum[0]+128,spectrum[1]);
 for(int j=0;j<4;j++)swap(spectrum[1][j],spectrum[1][(j<2?24:32)+j]);
 CK(cudaMemcpyToSymbol(m2,spectrum,sizeof(spectrum)));
 mt19937_64 rng(seed);normal_distribution<double> normal;double noise[2][124];
 for(auto& row:noise)for(auto& x:row)x=seed?.01*normal(rng):0.;
 for(int arm=0;arm<6;arm++){
  double s=arm<3?1.25:1.5,eps=arm%3==0?0:arm%3==1?.08:-.08;
  double *eig=spectrum[arm/3];
  char name[128];snprintf(name,sizeof(name),"profile-%g-%g.txt",s,h);
  f=fopen(name,"r");if(!f)return 4;
  for(auto &row:tab)for(double &v:row)if(fscanf(f,"%lf",&v)!=1)return 5;
  fclose(f);
  a[arm*(N+1)].H=1.;
  for(int i=1;i<=N;i++){
   double r=i*h;auto &c=a[arm*(N+1)+i];
   if(i<=end)for(int j=0;j<2;j++){
    c.z[2*j]=tab[i][j+1];c.p[2*j+1]=c.z[2*j]*tab[i][3+j];
   }
   double ybase=i<=end?tab[i][0]:r+(tab[end][0]-128);
   for(int k=4;k<124;k++){c.z[k]=c.z[0]*noise[0][k];c.p[k]=.4*c.z[2]*noise[1][k];}
   double shift=0,rate=0;
   for(int l=0;l<2;l++){
    double width=l?144:72,center=(l^flip)?1440:960;
    double x=clamp((r/sqrt(B)-center)/width,-1.,1.);
    double amp=(l?-.5:1.)*eps;
    shift+=amp*width*(16./35+x*(1+x*x*(-1+x*x*(.6-x*x/7))));
    rate+=amp*pow(1-x*x,3);
   }
   c.y=ybase+sqrt(B)*shift/2;
   for(int k=0;k<124;k++)c.R+=eig[k]*c.z[k]*c.z[k]/B;
   update(c);c.v=(1+coefficient*(c.H-1))*sqrt(B)*rate/2;
  }
 }
 double *out;Cell *g;size_t bytes=a.size()*sizeof(Cell);
 constexpr int P=19201*6*13,E=301*6*7;
 CK(cudaMalloc(&g,bytes));CK(cudaMemcpy(g,a.data(),bytes,cudaMemcpyHostToDevice));
 CK(cudaMalloc(&out,(P+E)*sizeof(double)));CK(cudaMemset(out,0,(P+E)*sizeof(double)));
 dim3 grid(N-1,6);double b=1/(2-cbrt(2.));
 auto step=[&](double d){
  drift<<<grid,128>>>(g,N,d/2);shear<<<grid,128>>>(g,N,d/2);
  kick<<<grid,128>>>(g,N,h,d);
  shear<<<grid,128>>>(g,N,d/2);drift<<<grid,128>>>(g,N,d/2);
 };
 int every=lround(.125/dt);
 for(int t=0;t<=19200*every;t++){
  if(t%every==0)observe<<<6,1>>>(g,N,h,out+t/every*6*13);
  if(t%(64*every)==0)energy<<<dim3(N,6),128>>>(g,N,h,out+P+t/(64*every)*6*7);
  if(t==19200*every)break;
  step(b*dt);step((1-2*b)*dt);step(b*dt);
  if(t%4096==0){CK(cudaGetLastError());CK(cudaDeviceSynchronize());fprintf(stderr,"%.2f\n",t*dt);}
 }
 vector<double> result(P+E);
 CK(cudaGetLastError());CK(cudaMemcpy(result.data(),out,result.size()*sizeof(double),cudaMemcpyDeviceToHost));
 if(fwrite(result.data(),sizeof(double),result.size(),stdout)!=result.size())return 6;
}
