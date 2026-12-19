#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <iostream>
#include <iomanip>
#include <vector>
#include <array>
#include <algorithm>
using namespace std;
#define OK(x) do{auto t_status=(x);if(t_status!=cudaSuccess){cerr<<cudaGetErrorString(t_status)<<endl;return 1;}}while(0)
constexpr double pi=3.14159265358979323846,K=.20890894205034952,A=84.79318771573914,dt=.2;
struct Config{int m,n,steps,r; double width,q,eps,v,omega,a,b,cell[5];};
struct Row{double f[8];};
__device__ double acc(double u,double lap){
 return lap+u*(-1+.1*log(fmax(1.e-100,u*u)));
}
__device__ double V(double u){return .5*u*u*(1.1-.1*log(fmax(1.e-100,u*u)));}
__device__ double advance(double u,double p,double a){return 2*u-p+.04*a;}
__global__ void vacuum(double*B,int steps){
 B[0]=B[1]=A;
 for(int j=1;j<=steps+1;j++){
  double lap=0;
  #pragma unroll
  for(int o=0;o<12;o++)lap+=(o<6?K:1.)*(-2*B[j]);
  B[j+1]=advance(B[j],B[j-1],acc(B[j],lap));
 }
}
__global__ void init(Config c,double*u,double*p){
 int j=blockIdx.x*256+threadIdx.x,m=c.m;
 if(j>=m*m*c.n)return;
 int x=j%m,y=j/m%m,w=j/(m*m),W=(w+c.n-250)%c.n; if(W>c.n/2)W-=c.n;
 double X=dt*(x>m/2?x-m:x),Y=dt*(y>m/2?y-m:y),z=dt*W;
 double B=(x+y+w)%2?-A:A;
 double sign=c.r<0?B/A:1.;
 double U=sign*c.eps*c.cell[x%5]*exp(-(X*X+Y*Y+z*z)/(2*c.width*c.width));
 double z0=z+dt*c.v,P=sign*c.eps*c.cell[x%5]*exp(-(X*X+Y*Y+z0*z0)/(2*c.width*c.width));
 for(int k=0;k<5;k++){
  double a=c.q*W+2*pi*k/5,s=sin(a),f=cos(a);
  u[5*j+k]=B+U*f;
  p[5*j+k]=B+P*(f*c.a-s*c.b);
 }
}
__device__ double reduce(double a){
 __shared__ double s[8];int j=threadIdx.x;
 for(int k=16;k;k/=2)a+=__shfl_down_sync(0xffffffff,a,k);
 if(!(j%32))s[j/32]=a;
 __syncthreads();
 double b=j<8?s[j]:0.;
 if(j<32)for(int k=16;k;k/=2)b+=__shfl_down_sync(0xffffffff,b,k);
 __syncthreads();
 return b;
}
template<bool sample>
__global__ void evolve(int m,int n,const double*u,double*p,const double*B,int tick,Row*parts){
 int a=m*5,b=a*m,N=n*b;
 int i=sample?blockIdx.y*b+blockIdx.x*256+threadIdx.x:blockIdx.x*256+threadIdx.x;
 bool valid=sample?blockIdx.x*256+threadIdx.x<b:i<N;
 Row r={};
 if(valid){
  int j=i/5,x=j%m,y=j/m%m,w=j/(m*m),z=i%5;
  int h=x%5;
  int offsets[12]={x==m-1?5-a:5,x?-5:a-5,(y==m-1?a-b:a)+(z+h)%5-z,(y?-a:b-a)+(z+5-h)%5-z,w==n-1?b-N:b,w?-b:N-b,
   x>=m-5?25-a:25,x<5?a-25:-25,y>=m-5?5*a-b:5*a,y<5?b-5*a:-5*a,w>=n-5?5*b-N:5*b,w<5?N-5*b:-5*b};
  double q=u[i],lap=0,db=0,cross=0,sgn=(x+y+w)%2?-1.:1.;
  double bg=sample?sgn*B[tick+1]:0;
  #pragma unroll
  for(int o=0;o<12;o++){
   double weight=o<6?K:1.,d=u[i+offsets[o]]-q;
   lap+=weight*d;
   if(sample){
    double gap=d+2*bg;
    db+=weight*gap*gap;cross-=weight*bg*gap;
   }
  }
  double next=advance(q,p[i],acc(q,lap));
  if(sample){
   double bp=sgn*B[tick],bn=sgn*B[tick+2];
   double dv=((next-bn)-(p[i]-bp))/(2*dt),vb=(bn-bp)/(2*dt);
   double positive=.5*dv*dv+.25*db;
   double dpot=V(q)-V(bg),du=q-bg;
   double signed_excess=positive+vb*dv+cross+dpot;
   double remainder=positive+dpot+acc(bg,0)*du;
   int dx=min(x,m-x),dy=min(y,m-y);
   double rho2=.04*(dx*dx+dy*dy);
   r.f[0]=positive;r.f[1]=remainder;r.f[2]=signed_excess;
   if(rho2<=256.+1.e-9){
    r.f[3]=positive;r.f[4]=remainder;r.f[5]=signed_excess;
   }
   r.f[6]=positive*rho2;r.f[7]=du*du;
  }
  p[i]=next;
 }
 if(sample){
  for(int o=0;o<8;o++){
   double f=reduce(r.f[o]);
   if(!threadIdx.x)parts[blockIdx.y*gridDim.x+blockIdx.x].f[o]=f;
  }
 }
}
__global__ void pair_init(Config c,const double *u,const double *p,double *v,double *r,int shift){
 int j=blockIdx.x*256+threadIdx.x,m=c.m;
 if(j>=m*m*c.n)return;
 int x=j%m,y=j/m%m,w=j/(m*m);
 int a=5*j,b=5*(((c.n-w)%c.n*m+y)*m+x);
 double bg=(x+y+w)%2?-A:A;
 for(int k=0;k<5;k++){
   v[a+k]=u[a+k]+u[b+(k+shift)%5]-bg;
   r[a+k]=p[a+k]+p[b+(k+shift)%5]-bg;
 }
}
__device__ double2 mode(const double *u,int a){
 double r=0,i=0;
 #pragma unroll
 for(int k=1;k<5;k++){
  double v=u[a+k]-u[a];r+=v*cos(2*pi*k/5);i-=v*sin(2*pi*k/5);
 }
 return make_double2(.4*r,.4*i);
}
__device__ double2 combine(double2 a,double2 b,double2 q){
 return make_double2(a.x+b.x*q.x-b.y*q.y,a.y+b.y*q.x+b.x*q.y);
}
__device__ double action(double2 a,double2 b){return (b.x*a.y-b.y*a.x)/dt;}
__global__ void monitor(Config c,const double *u,const double *p,const double*v,const double*r,int shift,Row *out){
 int w=blockIdx.x,m=c.m;
 Row s={};
 for(int j=threadIdx.x;j<m*m;j+=256){
  int x=j%m,y=j/m;
  int a=5*(w*m*m+j),b=5*((c.n-w)%c.n*m*m+j);
  int dx=min(x,m-x),dy=min(y,m-y);
  bool inside=dx*dx+dy*dy<=95*95&&min(w,c.n-w)<=95;
  double z[4]={},q[4]={};
  #pragma unroll
  for(int k=1;k<5;k++){
   double d=u[a+k]-u[a],e=v[a+k]-v[a],f=d+(u[b+(k+shift)%5]-u[b+shift]);
   double values[4]={d,e,f,e-f};
   for(int l=0;l<4;l++){z[l]+=values[l];q[l]+=values[l]*values[l];}
  }
  for(int l=0;l<4;l++){
   double M=q[l]-.2*z[l]*z[l];
   s.f[l]+=M;
   if(inside&&(l==1||l==2))s.f[l+5]+=M;
  }
  s.f[4]+=action(mode(v,a),mode(r,a));
  s.f[5]+=action(mode(u,a),mode(p,a));
 }
 for(int l=0;l<8;l++){
  double res=reduce(s.f[l]);if(!threadIdx.x)out[w].f[l]=res;
 }
}
__global__ void fit(Config c,const double *u,const double *p,const double*v,const double*r,double2 rot,int mid,Row *out){
 int m=c.m,n=c.n,s=blockIdx.z==0?1:-1;
 int w=(n+mid*s+int(blockIdx.x)-95)%n;
 int wt=(w+n+int(blockIdx.y)-50)%n;
 Row sum={};
 for(int j=threadIdx.x;j<191*191;j+=256){
  int dx=j%191-95,dy=j/191-95;
  if(dx*dx+dy*dy>95*95)continue;
  int x=(dx+m)%m,y=(dy+m)%m;
  int a=5*((w*m+y)*m+x),b=5*(((n-w)%n*m+y)*m+x),h=5*((wt*m+y)*m+x);
  auto z=combine(mode(u,a),mode(u,b),rot),q=combine(mode(p,a),mode(p,b),rot);
  auto e=mode(v,h),g=mode(r,h);
  sum.f[0]+=z.x*z.x+z.y*z.y+q.x*q.x+q.y*q.y;
  sum.f[1]+=e.x*e.x+e.y*e.y+g.x*g.x+g.y*g.y;
  sum.f[2]+=z.x*e.x+z.y*e.y+q.x*g.x+q.y*g.y;
  sum.f[3]+=z.x*e.y-z.y*e.x+q.x*g.y-q.y*g.x;
  sum.f[4]+=action(z,q);sum.f[5]+=action(e,g);
 }
 int index=(blockIdx.z*101+blockIdx.y)*191+blockIdx.x;
 for(int k=0;k<6;k++){
   double v0=reduce(sum.f[k]);if(!threadIdx.x)out[index].f[k]=v0;
 }
}
int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 cout<<setprecision(17);
 Config c;int id,shift;
 while(cin>>id>>c.m>>c.n>>c.steps>>c.r>>c.width>>c.q>>c.eps>>c.v>>c.omega>>c.a>>c.b){
  for(double &v:c.cell)cin>>v;
  cin>>shift;
  long long sites=5LL*c.m*c.m*c.n;
  if(sites>2147483200||c.m%10||c.n%10)return 3;
  int N=sites,nb=191*101*2;
  Row *out;double *u,*p,*v,*r;
  OK(cudaMalloc(&u,8ULL*N));OK(cudaMalloc(&p,8ULL*N));
  OK(cudaMalloc(&v,8ULL*N));OK(cudaMalloc(&r,8ULL*N));
  OK(cudaMalloc(&out,sizeof(Row)*nb));
  init<<<(N/5+255)/256,256>>>(c,u,p);
  pair_init<<<(N/5+255)/256,256>>>(c,u,p,v,r,shift);
  vector<Row> rows(nb);
  double2 rot=make_double2(cos(2*pi*shift/5),sin(2*pi*shift/5));
  for(int t=0;t<=c.steps;t++){
   evolve<false><<<(N+255)/256,256>>>(c.m,c.n,u,p,nullptr,t,out);
   evolve<false><<<(N+255)/256,256>>>(c.m,c.n,v,r,nullptr,t,out);
   bool scan=t==0||t==400||t==3240||t==3384||t==3540||t==3684||t==3840;
   if(t%40==0||scan){
    monitor<<<c.n,256>>>(c,u,p,v,r,shift,out);
    OK(cudaMemcpy(rows.data(),out,c.n*sizeof(Row),cudaMemcpyDeviceToHost));
    double cc=0.,ss=0.;Row sums={};
    for(int w=0;w<c.n;w++){
     cc+=cos(2*pi*w/c.n)*rows[w].f[0];ss+=sin(2*pi*w/c.n)*rows[w].f[0];
     for(int k=0;k<8;k++)sums.f[k]+=rows[w].f[k];
    }
    double center=c.n*atan2(ss,cc)/(2*pi);
    if(!isfinite(sums.f[1])||!isfinite(center)){cout<<"failed "<<t<<endl;return 4;}
    cout<<"total "<<t<<" "<<center<<" "<<hypot(cc,ss)/sums.f[0];
    for(double y:sums.f)cout<<" "<<y*.008;
    cout<<"\n";
    if(scan){
     int mid=floor(center+.5);
     fit<<<dim3(191,101,2),256>>>(c,u,p,v,r,rot,mid,out);
     OK(cudaMemcpy(rows.data(),out,nb*sizeof(Row),cudaMemcpyDeviceToHost));
     for(int sign=0;sign<2;sign++)for(int d=0;d<101;d++){
      Row s={};
      for(int j=0;j<191;j++)for(int k=0;k<6;k++)s.f[k]+=rows[(sign*101+d)*191+j].f[k];
      cout<<"fit "<<t<<" "<<sign<<" "<<d-50;
      for(int k=0;k<6;k++)cout<<" "<<s.f[k]*.008;
      cout<<"\n";
     }
    }
   }
   swap(u,p);swap(v,r);
  }
  OK(cudaGetLastError());OK(cudaDeviceSynchronize());
  cerr<<id<<" completed\n";cout.flush();
  for(double*q:{u,p,v,r})OK(cudaFree(q));
  OK(cudaFree(out));
 }
}
