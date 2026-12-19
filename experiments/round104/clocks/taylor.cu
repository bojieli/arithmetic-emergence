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
struct Config{int m,n,steps,r,ramp,hold,bg,bx,bw;double j; double width,q,eps,v,omega,a,b,cell[5],target,q2,v2,a2,b2,cell2[5];};
struct Row{double f[32];};
__device__ double acc(double u,double lap){
 return lap+u*(-1+.1*log(fmax(1.e-100,u*u)));
}
__device__ double V(double u){return .5*u*u*(1.1-.1*log(fmax(1.e-100,u*u)));}
__device__ double advance(double u,double p,double a){return 2*u-p+.04*a;}
__device__ int fold(int x,int n){
 int a=x<0?-x:x;if(a>=n)a-=n;return a<=n/2?a:n-a;
}
__device__ int idx(int x,int y,int w,int n){
 int m=n/2+1;
 return (fold(w,n)*m+fold(y,n))*m+fold(x,n);
}
__global__ void source(int n,double strength,double norm,double scale,double*src){
 int m=n/2+1,j=blockIdx.x*256+threadIdx.x;
 if(j>=m*m*m)return;
 int x=j%m,y=j/m%m,z=j/(m*m);
 double r2=.04*(x*x+y*y+z*z);
 double s=r2<=64*scale*scale?exp(-r2/(5.12*scale*scale))/norm:0.;
 src[j]=strength*(s-1./(.008*n*n*n));
 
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
__global__ void collapse(Row*parts,Row*out,int nb){
 int j=threadIdx.x,w=blockIdx.x;
 for(int k=0;k<32;k++){
  double v=0;
  for(int i=j;i<nb;i+=256)v+=parts[w*nb+i].f[k];
  double s=reduce(v);if(!j)out[w].f[k]=s;
 }
}
// Coefficients of eps and eps^2 in the neutral background, expanded at zero drive.
__global__ void neutral(int n,double2*u,double2*p,const double*source,double level,double U){
 int m=n/2+1,j=blockIdx.x*256+threadIdx.x;if(j>=m*m*m)return;
 int x=j%m,y=j/m%m,w=j/(m*m);
 double z=((x+y+w)&1)?-U:U,der=-.8+.2*log(fabs(z));
 double2 q=u[j];double a=der*q.x+level*source[j],b=der*q.y+.1*q.x*q.x/z;
 for(int k=-5;k<=5;k+=(k==-5?4:k==-1?2:4)){
  double f=abs(k)==1?K:1.;
  double2 X=u[idx(x+k,y,w,n)],Y=u[idx(x,y+k,w,n)],W=u[idx(x,y,w+k,n)];
  a+=f*((X.x-q.x)+(Y.x-q.x)+(W.x-q.x));b+=f*((X.y-q.y)+(Y.y-q.y)+(W.y-q.y));
 }
 p[j]=make_double2(2*q.x-p[j].x+.04*a,2*q.y-p[j].y+.04*b);
}
__device__ double2 rot(double2 x,double c,double s){return make_double2(c*x.x-s*x.y,s*x.x+c*x.y);}
__global__ void pulse(Config c,double2*u,double2*p){
 int i=blockIdx.x*256+threadIdx.x,m=c.m,N=m*m*m;
 if(i>=N)return;
 int x=i%m,y=i/m%m,w=i/(m*m),W=w>m/2?w-m:w;
 double X=.2*min(x,m-x),Y=.2*min(y,m-y),z=.2*W;
 double g=c.eps*c.cell[x%5],s=2*c.width*c.width;
 double a=g*exp(-(X*X+Y*Y+z*z)/s),d=z+.2*c.v;
 double b=g*exp(-(X*X+Y*Y+d*d)/s);
 double phi=c.q*W;
 u[i]=make_double2(a*cos(phi),a*sin(phi));p[i]=rot(make_double2(b*cos(phi),b*sin(phi)),c.a,c.b);
 u[i+N]=p[i+N]=u[i+2*N]=p[i+2*N]=make_double2(0.,0.);
}
__global__ void vary(Config c,const double2*base,const double2*u,double2*p,double U){
 int i=blockIdx.x*256+threadIdx.x,m=c.m,d=m*m,l=d*m;
 if(i>=l)return;
 int x=i%m,y=i/m%m,w=i/d;
 int o[12]={x==m-1?1-m:1,x?-1:m-1,y==m-1?m-d:m,y?-m:d-m,w==m-1?d-l:d,w?-d:l-d,
   x>=m-5?5-m:5,x<5?m-5:-5,y>=m-5?5*m-d:5*m,y<5?d-5*m:-5*m,w>=m-5?5*d-l:5*d,w<5?l-5*d:-5*d};
 double2 t=base[idx(x-c.bx,y,w-c.bw,m)];double z=((x+y+w)&1)?-U:U;
 double g=-.8+.2*log(fabs(z)),r=t.x/z,g1=.2*r,g2=.2*t.y/z-.1*r*r;
 double k=2*pi*c.r*(x%5)/5,co=cos(k),si=sin(k);
 double2 prev=make_double2(0.,0.),older=prev;
 #pragma unroll 1
 for(int j=0;j<3;j++){
  int index=i+j*l;double2 q=u[index];
  double a=g*q.x+g1*prev.x+g2*older.x,b=g*q.y+g1*prev.y+g2*older.y;
  #pragma unroll
  for(int h=0;h<12;h++){
   auto val=u[index+o[h]];
   if(h==2)val=rot(val,co,si);
   if(h==3)val=rot(val,co,-si);
   double wt=h<6?K:1.;
   a+=wt*(val.x-q.x);b+=wt*(val.y-q.y);
  }
  p[index]=make_double2(2*q.x-p[index].x+.04*a,2*q.y-p[index].y+.04*b);older=prev;prev=q;
 }
}
__global__ void measure(Config c,const double2*u,const double2*p,int tick,Row*part){
 int i=blockIdx.x*256+threadIdx.x,m=c.m,N=m*m*m;Row row={};
 if(i<N){
  int x=i%m,y=i/m%m,w=i/(m*m);
  double X=2*pi*x/m,W=2*pi*w/m;
  double R=.2*min(x,m-x),Y=.2*min(y,m-y);
  double z=.2*remainder(w-c.target*tick,double(m));
  double s2=c.width*c.width;
  double wide=exp(-.5*(R*R+Y*Y+z*z)/s2);
  double thin=(y==0 && min(x,m-x)<=2)?exp(-.5*z*z/.1225):0.;
  double k=c.q/.2,a=c.cell[x%5],co=cos(k*z),si=sin(k*z);
  for(int l=0;l<3;l++){
   double J=0.;
   for(int j=0;j<=l;j++){
    auto v=u[i+j*N],r=p[i+(l-j)*N];J+=(v.x*r.y-v.y*r.x)/.2;
   }
   auto v=rot(u[i+l*N],co,-si);
   double *t=row.f+8*l;
   t[0]=J*cos(X);t[1]=J*sin(X);t[2]=J*cos(W);t[3]=J*sin(W);
   t[4]=a*wide*v.x;t[5]=a*wide*v.y;t[6]=a*thin*v.x;t[7]=a*thin*v.y;
   if(l==0){
    row.f[24]=a*wide*(z*v.x/s2-k*v.y);row.f[25]=a*wide*(z*v.y/s2+k*v.x);
    row.f[26]=a*thin*(z*v.x/.1225-k*v.y);row.f[27]=a*thin*(z*v.y/.1225+k*v.x);
   }
   row.f[28+l]=J;
  }
 }
 for(int j=0;j<32;j++){
  double t=reduce(row.f[j]);if(!threadIdx.x)part[blockIdx.x].f[j]=t;
 }
}
int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 cout<<setprecision(17);Config c;int id;
 while(cin>>id>>c.m>>c.steps>>c.r>>c.width>>c.q>>c.eps>>c.v>>c.omega>>c.a>>c.b>>c.ramp>>c.hold>>c.bg>>c.j>>c.bx>>c.bw){
  c.n=c.m;
  for(double &x:c.cell)cin>>x;
  cin>>c.target>>c.q2>>c.v2>>c.a2>>c.b2;
  for(double &x:c.cell2)cin>>x;
  Config cfg[2]={c,c};cfg[1].r=2;cfg[1].q=c.q2;cfg[1].v=c.v2;cfg[1].a=c.a2;cfg[1].b=c.b2;
  for(int i=0;i<5;i++)cfg[1].cell[i]=c.cell2[i];
  int n=c.n,m=n/2+1,L=m*m*m,N=n*n*n,nb=(N+255)/256;
  Row *part,*out;double2 *u[2],*p[2],*bu,*bp;double *bs;
  OK(cudaMalloc(&bs,8ULL*L));
  for(double2** v:{&bu,&bp}){OK(cudaMalloc(v,16ULL*L));OK(cudaMemset(*v,0,16ULL*L));}
  OK(cudaMalloc(&part,sizeof(Row)*nb));OK(cudaMalloc(&out,sizeof(Row)));
  for(int j=0;j<2;j++){
   OK(cudaMalloc(&u[j],48ULL*N));OK(cudaMalloc(&p[j],48ULL*N));
   pulse<<<nb,256>>>(cfg[j],u[j],p[j]);
  }
  double norm=0.,scale=c.width/9.6;
  for(int x=-50;x<=50;x++)for(int y=-50;y<=50;y++)for(int z=-50;z<=50;z++){
   double q=.04*(x*x+y*y+z*z);if(q<=64*scale*scale)norm+=.008*exp(-q/(5.12*scale*scale));
  }
  source<<<(L+255)/256,256>>>(n,c.j,norm,scale,bs);
  double B=A+.04*A*(-12*(1+K)-1+.2*log(A)),carrier[8]={A,B,-B,-A,-A,-B,B,A};
  for(int t=-c.ramp-c.hold;t<=c.steps;t++){
   double U=carrier[(t+c.ramp+c.hold)%8];
   double level=t< -c.hold?.5-.5*cos(pi*(t+c.ramp+c.hold)/c.ramp):1.;
   if(t>=0){
    if(t%8==0){
     cout<<id<<" "<<t;
     for(int j=0;j<2;j++){
      measure<<<nb,256>>>(cfg[j],u[j],p[j],t,part);collapse<<<1,256>>>(part,out,nb);
      Row total;OK(cudaMemcpy(&total,out,sizeof(Row),cudaMemcpyDeviceToHost));
      for(double v:total.f)cout<<" "<<v;
     }
     cout<<"\n";
    }
    for(int j=0;j<2;j++){vary<<<nb,256>>>(cfg[j],bu,u[j],p[j],U);swap(u[j],p[j]);}
   }
   neutral<<<(L+255)/256,256>>>(n,bu,bp,bs,level,U);swap(bu,bp);
  }
  OK(cudaGetLastError());OK(cudaDeviceSynchronize());cerr<<id<<" completed\n";cout.flush();
  for(int j=0;j<2;j++){OK(cudaFree(u[j]));OK(cudaFree(p[j]));}
  OK(cudaFree(bu));OK(cudaFree(bp));OK(cudaFree(bs));OK(cudaFree(part));OK(cudaFree(out));
 }
}
