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
struct Config{int mask;double scale,gamma,strength; int m,n,steps,r,ramp,hold,bg,bx,bw;double j; double width,q,eps,v,omega,a,b,cell[5],target,q2,v2,a2,b2,cell2[5];};
struct Row{double f[40];};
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
__global__ void start(int n,int bg,double strength,double norm,double scale,double*u,double*p,double*src){
 int m=n/2+1,j=blockIdx.x*256+threadIdx.x;
 if(j>=m*m*m)return;
 int x=j%m,y=j/m%m,z=j/(m*m);
 double r2=.04*(x*x+y*y+z*z);
 double s=r2<=64*scale*scale?exp(-r2/(5.12*scale*scale))/norm:0.;
 src[j]=strength*(s-1./(.008*n*n*n));
 u[j]=p[j]=((x+y+z)%2?-A:A)*bg;
}
__global__ void relax(int n,double*u,double*p,double*src,double level){
 int m=n/2+1,j=blockIdx.x*256+threadIdx.x;
 if(j>=m*m*m)return;
 int x=j%m,y=j/m%m,w=j/(m*m);
 double q=u[j],lap=0;
 for(int t=1;t<=5;t+=4){
  double d=0;
  for(int a=-t;a<=t;a+=2*t){
   d+=u[idx(x+a,y,w,n)]-q;
   d+=u[idx(x,y+a,w,n)]-q;
   d+=u[idx(x,y,w+a,n)]-q;
  }
  lap+=(t==1?K:1.)*d;
 }
 p[j]=advance(q,p[j],acc(q,lap)+level*src[j]);
}
__global__ void logbg(Config c,const double*u,double2*track,int tick){
 int i=blockIdx.x*256+threadIdx.x;if(i>=c.n)return;
 double a=u[idx(-c.bx,0,i-c.bw,c.m)];
 double b=(u[idx(1-c.bx,0,i-c.bw,c.m)]-u[idx(-1-c.bx,0,i-c.bw,c.m)])/.4;
 double2& dest=track[i+(tick/8)*c.n];
 if(tick%8==0)dest=make_double2(a/8,b/8);
 else{dest.x+=a/8;dest.y+=b/8;}
}
__global__ void init(Config c,double*u,double*p,double*bu,double*bp,double*bs,double*src){
 int j=blockIdx.x*256+threadIdx.x,m=c.m;
 if(j>=m*m*c.n)return;
 int x=j%m,y=j/m%m,w=j/(m*m),W=w>c.n/2?w-c.n:w;
 double X=dt*(x>m/2?x-m:x),Y=dt*(y>m/2?y-m:y),z=dt*W;
 int index=idx(x-c.bx,y,w-c.bw,m);double B=bu[index];src[j]=bs[index];
 double parity=(x+y+w)%2?-1.:1.,e1=c.mask&1?parity:1.,e2=c.mask&2?parity:1.;
 double U=e1*c.eps*c.cell[x%5]*exp(-(X*X+Y*Y+z*z)/(2*c.width*c.width));
 double z0=z+dt*c.v,P=e1*c.eps*c.cell[x%5]*exp(-(X*X+Y*Y+z0*z0)/(2*c.width*c.width));
 for(int k=0;k<5;k++){
  double a=c.q*W+2*pi*c.r*k/5,s=sin(a),f=cos(a);
  u[5*j+k]=B+U*f;
  p[5*j+k]=bp[index]+P*(f*c.a-s*c.b);
  double v=c.q2*W+4*pi*k/5,k0=e2*c.eps*c.cell2[x%5],z1=z+dt*c.v2;
  u[5*j+k]+=k0*exp(-(X*X+Y*Y+z*z)/(2*c.width*c.width))*cos(v);
  p[5*j+k]+=k0*exp(-(X*X+Y*Y+z1*z1)/(2*c.width*c.width))*(cos(v)*c.a2-sin(v)*c.b2);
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
  double next=advance(q,p[i],acc(q,lap)+B[j]);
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
__global__ void collapse(Row*parts,Row*out,int nb){
 int j=threadIdx.x,w=blockIdx.x;
 for(int k=0;k<40;k++){
  double v=0;
  for(int i=j;i<nb;i+=256)v+=parts[w*nb+i].f[k];
  double s=reduce(v);if(!j)out[w].f[k]=s;
 }
}
constexpr double C=12*(1+K);
__device__ void around(int i,int m,int o[12],int shift[12]){
 int d=m*m,l=m*d,x=i%m,y=(i/m)%m,w=i/d;
 o[0]=x==m-1?1-m:1;o[1]=x?-1:m-1;o[2]=y==m-1?m-d:m;o[3]=y?-m:d-m;
 o[4]=w==m-1?d-l:d;o[5]=w?-d:l-d;
 o[6]=x>=m-5?5-m:5;o[7]=x<5?m-5:-5;o[8]=y>=m-5?5*m-d:5*m;o[9]=y<5?d-5*m:-5*m;
 o[10]=w>=m-5?5*d-l:5*d;o[11]=w<5?l-5*d:-5*d;
 for(int j=0;j<12;j++)shift[j]=j==2?x%5:j==3?5-x%5:0;
}
// L is the positive weighted difference operator. For each visible cell compute
// b=P(w Lw), T=S w and the local acceleration before the two outer stencils.
__global__ void prepare(int m,double gamma,const double*u,const double*source,double*b,double*T,double*a){
 int i=blockIdx.x*256+threadIdx.x;if(i>=m*m*m)return;
 int o[12],shift[12];around(i,m,o,shift);
 double q[5],lap[5]={},mean=0,dl=0;
 #pragma unroll
 for(int k=0;k<5;k++){q[k]=u[5*i+k];mean+=q[k];}
 mean*=.2;
 #pragma unroll
 for(int j=0;j<12;j++){
  double w=j<6?K:1.;
  #pragma unroll
  for(int k=0;k<5;k++)lap[k]+=w*(q[k]-u[5*(i+o[j])+(k+shift[j])%5]);
 }
 #pragma unroll
 for(int k=0;k<5;k++)dl+=lap[k];
 dl*=.2;
 double S=mean-dl/C,B=0;
 #pragma unroll
 for(int k=0;k<5;k++){
  double w=q[k]-mean,lw=lap[k]-dl;
  B+=w*lw;T[5*i+k]=S*w;
  a[5*i+k]=acc(q[k],-lap[k])+source[i]+gamma*S*lw;
 }
 b[i]=.2*B;
}
__global__ void advance_coupled(int m,double gamma,const double*u,double*p,const double*b,const double*T,const double*a){
 int i=blockIdx.x*256+threadIdx.x;if(i>=m*m*m)return;
 int o[12],shift[12];around(i,m,o,shift);
 double t[5],lt[5]={},lb=0,avg=0;
 #pragma unroll
 for(int k=0;k<5;k++)t[k]=T[5*i+k];
 #pragma unroll
 for(int j=0;j<12;j++){
  double w=j<6?K:1.;
  lb+=w*(b[i]-b[i+o[j]]);
  #pragma unroll
  for(int k=0;k<5;k++)lt[k]+=w*(t[k]-T[5*(i+o[j])+(k+shift[j])%5]);
 }
 #pragma unroll
 for(int k=0;k<5;k++)avg+=lt[k];
 avg*=.2;
 double db=b[i]-lb/C;
 #pragma unroll
 for(int k=0;k<5;k++){
  int pos=5*i+k;
  double acceleration=a[pos]+gamma*(db+lt[k]-avg);
  p[pos]=advance(u[pos],p[pos],acceleration);
 }
}
struct Four {double v[4];};
__global__ void field(int n,const double*x,const double*y,double*S){
 int h=n/2+1,i=blockIdx.x*256+threadIdx.x;
 if(i>=h*h*h)return;
 int a=i%h,b=i/h%h,c=i/(h*h);
 double z=.25*(x[i]-y[i]);
 for(int k=-5;k<=5;k+=(k==-5?4:k==-1?2:4)){
  int X=idx(a+k,b,c,n),Y=idx(a,b+k,c,n),W=idx(a,b,c+k,n);
  z+=.5*(abs(k)==1?K:1.)/C*((x[X]-y[X])+(x[Y]-y[Y])+(x[W]-y[W]));
 }
 S[i]=z;
}
__global__ void products(Config c,const double*b,const double*S,const double*x,const double*y,Four*part){
 int m=c.m,i=blockIdx.x*256+threadIdx.x;Four row={};
 if(i<m*m*m){
  int X=i%m-c.bx,Y=i/m%m,W=i/(m*m)-c.bw;
  int l=idx(X,Y,W,m);
  row.v[0]=b[i];row.v[1]=b[i]*S[l];
  row.v[2]=b[i]*.5*(S[idx(X+5,Y,W,m)]-S[idx(X-5,Y,W,m)]);
  row.v[3]=b[i]*.5*(x[l]-y[l]);
 }
 for(int j=0;j<4;j++){
  double a=reduce(row.v[j]);if(!threadIdx.x)part[blockIdx.x].v[j]=a;
 }
}
__global__ void sumFour(Four*part,Four*out,int nb){
 int i=threadIdx.x;
 for(int j=0;j<4;j++){
  double a=0;for(int k=i;k<nb;k+=256)a+=part[k].v[j];
  double v=reduce(a);if(!i)out->v[j]=v;
 }
}
using Z=double2;
__device__ double dot(Z a,Z b){return a.x*b.x+a.y*b.y;}
__device__ double cross(Z a,Z b){return a.x*b.y-a.y*b.x;}
__device__ Z harmonic(const double*u,int i,int r){
 Z z={};
 #pragma unroll
 for(int k=1;k<5;k++){
  double a=.4*(u[5*i+k]-u[5*i]),t=2*pi*r*k/5;
  z.x+=a*cos(t);z.y-=a*sin(t);
 }
 return z;
}
__global__ void overlap(int m,const double*u0,const double*p0,const double*u1,const double*p1,const double*u2,const double*p2,Row*part){
 int i=blockIdx.x*256+threadIdx.x;
 Row row={};
 if(i<m*m*m){
  int x=i%m,ip=i+(x>=m-5?5-m:5),im=i+(x<5?m-5:-5);
  for(int r=1;r<=2;r++){
   double*t=row.f+20*(r-1);Z z0={},y0={};
   #pragma unroll
   for(int j=0;j<3;j++){
    const double*u=j==0?u0:j==1?u1:u2;const double*p=j==0?p0:j==1?p1:p2;
    Z z=harmonic(u,i,r),y=harmonic(p,i,r),a=harmonic(u,ip,r),b=harmonic(u,im,r);
    if(j==0){z0=z;y0=y;}
    t[6*j]=cross(z,y)/dt;
    t[6*j+1]=.5*(dot(a,y)-dot(b,y))/dt;
    t[6*j+2]=(cross(z0,y)-cross(y0,z))/(2*dt);
    t[6*j+3]=(dot(y0,z)-dot(z0,y))/(2*dt);
    t[6*j+4]=t[6*j]*cos(2*pi*x/m);t[6*j+5]=t[6*j]*sin(2*pi*x/m);
   }
  }
 }
 for(int k=0;k<40;k++){double v=reduce(row.f[k]);if(!threadIdx.x)part[blockIdx.x].f[k]=v;}
}
int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 cout<<setprecision(17);Config c;int id;
 while(cin>>id>>c.m>>c.steps>>c.r>>c.width>>c.q>>c.eps>>c.v>>c.omega>>c.a>>c.b>>c.ramp>>c.hold>>c.bg>>c.j>>c.bx>>c.bw){
  c.n=c.m;c.scale=c.width/9.6;
  for(double &x:c.cell)cin>>x;
  cin>>c.target>>c.q2>>c.v2>>c.a2>>c.b2;
  for(double &x:c.cell2)cin>>x;
  cin>>c.gamma>>c.strength>>c.mask;
  int n=c.n,m=n/2+1,L=m*m*m,N=n*n*n,nb=(N+255)/256,blocks=(L+255)/256;
  Row *part,*out;Four *pieces,*sums;
  double *u[3],*p[3],*src[3],*bu[3],*bp[3],*bs[3],*b=nullptr,*T=nullptr,*a=nullptr,*S=nullptr;
  OK(cudaMalloc(&part,sizeof(Row)*nb));OK(cudaMalloc(&out,sizeof(Row)*(1+c.steps/8)));
  if(c.gamma!=0){
   OK(cudaMalloc(&b,8ULL*N));OK(cudaMalloc(&T,40ULL*N));OK(cudaMalloc(&a,40ULL*N));
   OK(cudaMalloc(&S,8ULL*L));OK(cudaMalloc(&pieces,sizeof(Four)*nb));OK(cudaMalloc(&sums,sizeof(Four)*(c.steps+1)));
  }
  double norm=0.;
  for(int x=-50;x<=50;x++)for(int y=-50;y<=50;y++)for(int z=-50;z<=50;z++){
   double q=.04*(x*x+y*y+z*z);if(q<=64*c.scale*c.scale)norm+=.008*exp(-q/(5.12*c.scale*c.scale));
  }
  for(int i=0;i<3;i++){
   OK(cudaMalloc(&u[i],40ULL*N));OK(cudaMalloc(&p[i],40ULL*N));OK(cudaMalloc(&src[i],8ULL*N));
   for(double** v:{&bu[i],&bp[i],&bs[i]})OK(cudaMalloc(v,8ULL*L));
   double j=i==0?0:i==1?c.strength:-c.strength;
   start<<<blocks,256>>>(n,c.bg,j,norm,c.scale,bu[i],bp[i],bs[i]);
   for(int t=-c.ramp-c.hold;t<0;t++){
    double level=t< -c.hold?.5-.5*cos(pi*(t+c.ramp+c.hold)/c.ramp):1.;
    relax<<<blocks,256>>>(n,bu[i],bp[i],bs[i],level);swap(bu[i],bp[i]);
   }
   init<<<nb,256>>>(c,u[i],p[i],bu[i],bp[i],bs[i],src[i]);
  }
  for(int t=0;t<=c.steps;t++){
   if(t%8==0){
    overlap<<<nb,256>>>(n,u[0],p[0],u[1],p[1],u[2],p[2],part);
    collapse<<<1,256>>>(part,out+t/8,nb);
   }
   for(int i=0;i<3;i++){
    if(c.gamma!=0){
     prepare<<<nb,256>>>(n,c.gamma,u[i],src[i],b,T,a);
     if(i==0){
      field<<<blocks,256>>>(n,bu[1],bu[2],S);
      products<<<nb,256>>>(c,b,S,bu[1],bu[2],pieces);
      sumFour<<<1,256>>>(pieces,sums+t,nb);
      for(int j=1;j<3;j++){relax<<<blocks,256>>>(n,bu[j],bp[j],bs[j],1.);swap(bu[j],bp[j]);}
     }
     advance_coupled<<<nb,256>>>(n,c.gamma,u[i],p[i],b,T,a);
    }else evolve<false><<<(5*N+255)/256,256>>>(n,n,u[i],p[i],src[i],t,nullptr);
    swap(u[i],p[i]);
   }
  }
  vector<Row> data(1+c.steps/8);vector<Four> source(c.steps+1);
  OK(cudaMemcpy(data.data(),out,sizeof(Row)*data.size(),cudaMemcpyDeviceToHost));
  if(c.gamma!=0)OK(cudaMemcpy(source.data(),sums,sizeof(Four)*source.size(),cudaMemcpyDeviceToHost));
  for(int t=0;t<=c.steps;t++){
   cout<<id<<" "<<t;
   for(double v:source[t].v)cout<<" "<<v;
   if(t%8==0)for(double v:data[t/8].f)cout<<" "<<v;
   cout<<"\n";
  }
  OK(cudaGetLastError());OK(cudaDeviceSynchronize());cerr<<id<<" completed\n";cout.flush();
  for(int i=0;i<3;i++)for(double*v:{u[i],p[i],src[i],bu[i],bp[i],bs[i]})OK(cudaFree(v));
  for(double*v:{b,T,a,S})if(v)OK(cudaFree(v));OK(cudaFree(part));OK(cudaFree(out));
  if(c.gamma!=0){OK(cudaFree(pieces));OK(cudaFree(sums));}
 }
}
