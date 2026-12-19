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
struct Config{int m,n,steps,r,ramp,hold,bg,bx,bw;double j; double width,q,eps,v,omega,a,b,cell[5];};
struct Row{double f[10];};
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
__global__ void start(int n,int bg,double strength,double norm,double*u,double*p,double*src){
 int m=n/2+1,j=blockIdx.x*256+threadIdx.x;
 if(j>=m*m*m)return;
 int x=j%m,y=j/m%m,z=j/(m*m);
 double r2=.04*(x*x+y*y+z*z);
 double s=r2<=64?exp(-r2/5.12)/norm:0.;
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
 double U=c.eps*c.cell[x%5]*exp(-(X*X+Y*Y+z*z)/(2*c.width*c.width));
 double z0=z+dt*c.v,P=c.eps*c.cell[x%5]*exp(-(X*X+Y*Y+z0*z0)/(2*c.width*c.width));
 for(int k=0;k<5;k++){
  double a=c.q*W+2*pi*c.r*k/5,s=sin(a),f=cos(a);
  u[5*j+k]=B+U*f;
  p[5*j+k]=bp[index]+P*(f*c.a-s*c.b);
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
 for(int k=0;k<10;k++){
  double v=0;
  for(int i=j;i<nb;i+=256)v+=parts[w*nb+i].f[k];
  double s=reduce(v);if(!j)out[w].f[k]=s;
 }
}
__global__ void observe(Config c,const double*u,const double*p,const double*B,int t,double2*out){
 int w=blockIdx.x*256+threadIdx.x;if(w>=c.n)return;
 double re=0,im=0,norm=0;
 for(int j=-2;j<=2;j++){
  int x=(j+c.m)%c.m;
  double a=c.cell[x%5],s=(x+w)%2?-1.:1.;
  norm+=a*a;
  for(int k=0;k<5;k++){
   int idx=5*(w*c.m*c.m+x)+k;
   double diff=u[idx]-u[idx-k],angle=2*pi*c.r*k/5;
   re+=a*diff*cos(angle);
   im-=a*diff*sin(angle);
  }
 }
 double f=.4/norm;
 out[w]=make_double2(f*re,f*im);
}
__global__ void harmonic(Config c,const double*u,const double*p,Row*parts,const double*src){
 int m=c.m,n=c.n,w=blockIdx.y;
 int j=blockIdx.x*256+threadIdx.x;
 double energy=0,current=0;
 bool inner=false;
 if(j<m*m){
  int x=j%m,y=j/m;
  int dx=min(x,m-x),dy=min(y,m-y);
  inner=.04*(dx*dx+dy*dy)<=256.+1.e-9;
  int a=5*m,b=a*m,N=n*b,h=x%5,i=w*b+5*j;
  int offsets[12]={x==m-1?5-a:5,x?-5:a-5,y==m-1?a-b:a,y?-a:b-a,w==n-1?b-N:b,w?-b:N-b,
   x>=m-5?25-a:25,x<5?a-25:-25,y>=m-5?5*a-b:5*a,y<5?b-5*a:-5*a,w>=n-5?5*b-N:5*b,w<5?N-5*b:-5*b};
  double lap[5]={},vel[5],avg=0,vs=0;
  for(int k=0;k<5;k++)avg+=u[i+k];
  avg*=.2;
  for(int o=0;o<12;o++){
   double weight=o<6?K:1.;
   double d[5],s=0;
   int shift=o==2?h:o==3?5-h:0;
   for(int k=0;k<5;k++){
    d[k]=u[i+offsets[o]+(k+shift)%5]-u[i+k];
    s+=d[k];lap[k]+=weight*d[k];
   }
   for(int k=0;k<5;k++){
    double r=d[k]-.2*s;
    energy+=.25*weight*r*r;
   }
  }
  double a1=0,b1=0,a0=0,b0=0;
  for(int k=0;k<5;k++){
   double q=u[i+k],next=advance(q,p[i+k],acc(q,lap[k])+src[w*m*m+j]);
   vel[k]=(next-p[i+k])/(2*dt);
   vs+=vel[k];
   double d=q-avg;
   energy+=.5*d*d*(1.1-.2*log(fabs(avg)))-.1*(q*q*log1p(d/avg)-d*avg);
   double phase=2*pi*c.r*k/5;
   a1+=cos(phase)*(q-avg);b1-=sin(phase)*(q-avg);
   a0+=cos(phase)*(p[i+k]-p[i]);b0-=sin(phase)*(p[i+k]-p[i]);
  }
  for(int k=0;k<5;k++){double r=vel[k]-.2*vs;energy+=.5*r*r;}
  current=.16*(a1*b0-a0*b1)/dt;
 }
 double tx=2*pi*(j%m)/m,ty=2*pi*(j/m)/m;
 double data[10]={energy,current,energy*cos(tx),energy*sin(tx),energy*cos(ty),energy*sin(ty),current*cos(tx),current*sin(tx),current*cos(ty),current*sin(ty)};
 for(int k=0;k<10;k++){
  double r=reduce(data[k]);
  if(!threadIdx.x)parts[w*gridDim.x+blockIdx.x].f[k]=r;
 }
}

int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 cout<<setprecision(17);
 Config c;int id;
 while(cin>>id>>c.m>>c.steps>>c.r>>c.width>>c.q>>c.eps>>c.v>>c.omega>>c.a>>c.b>>c.ramp>>c.hold>>c.bg>>c.j>>c.bx>>c.bw){
  c.n=c.m;
  for(double &x:c.cell)cin>>x;
  int n=c.n,m=n/2+1,L=m*m*m,N=5*n*n*n,nb=(n*n+255)/256;
  Row *part,*out;double *u,*p,*src,*bu,*bp,*bs;double2 *track,*sig;
  for(double** t:{&u,&p})OK(cudaMalloc(t,8ULL*N));
  OK(cudaMalloc(&src,8ULL*(N/5)));
  for(double** t:{&bu,&bp,&bs})OK(cudaMalloc(t,8ULL*L));
  OK(cudaMalloc(&part,sizeof(Row)*nb*n));OK(cudaMalloc(&out,sizeof(Row)*n));
  OK(cudaMalloc(&track,sizeof(double2)*n*(1+c.steps/8)));OK(cudaMalloc(&sig,sizeof(double2)*n));
  double norm=0.;
  for(int x=-40;x<=40;x++)for(int y=-40;y<=40;y++)for(int z=-40;z<=40;z++){
   double q=.04*(x*x+y*y+z*z);if(q<=64)norm+=.008*exp(-q/5.12);
  }
  start<<<(L+255)/256,256>>>(n,c.bg,c.j,norm,bu,bp,bs);
  for(int t=-c.ramp-c.hold;t<c.steps+8;t++){
   double level=t< -c.hold?.5-.5*cos(pi*(t+c.ramp+c.hold)/c.ramp):1.;
   if(t==0)init<<<(N/5+255)/256,256>>>(c,u,p,bu,bp,bs,src);
   if(t>=0)logbg<<<(n+255)/256,256>>>(c,bu,track,t);
   relax<<<(L+255)/256,256>>>(n,bu,bp,bs,level);swap(bu,bp);
  }
  vector<Row> y(n);vector<double2> z(n),info(n*(1+c.steps/8));
  OK(cudaMemcpy(info.data(),track,sizeof(double2)*info.size(),cudaMemcpyDeviceToHost));
  for(int t=0;t<=c.steps;t++){
   if(t%8==0){
    harmonic<<<dim3(nb,n),256>>>(c,u,p,part,src);
    collapse<<<n,256>>>(part,out,nb);
    observe<<<(n+255)/256,256>>>(c,u,p,nullptr,t,sig);
    OK(cudaMemcpy(y.data(),out,sizeof(Row)*n,cudaMemcpyDeviceToHost));
    OK(cudaMemcpy(z.data(),sig,sizeof(double2)*n,cudaMemcpyDeviceToHost));
    Row total={};double re[2]={},im[2]={};
    for(int w=0;w<n;w++){
     for(int j=0;j<10;j++)total.f[j]+=y[w].f[j];
     for(int b=0;b<2;b++){re[b]+=y[w].f[b]*cos(2*pi*w/n);im[b]+=y[w].f[b]*sin(2*pi*w/n);}
    }
    int w0=round(t*c.v);
    cout<<id<<" "<<t<<" "<<w0;
    for(int b=0;b<2;b++){
     double d=total.f[b];
     cout<<" "<<d*.008;
     for(int j=0;j<2;j++){
      int a=2+4*b+2*j;
      cout<<" "<<dt*n*atan2(total.f[a+1],total.f[a])/(2*pi);
     }
     cout<<" "<<dt*n*atan2(im[b],re[b])/(2*pi);
    }
    for(int j=-12;j<=12;j++){
     int w=(w0+j+n)%n;auto a=z[w],b=info[n*(t/8)+w];
     cout<<" "<<a.x<<" "<<a.y<<" "<<b.x<<" "<<b.y;
    }
    cout<<"\n";
   }
   if(t<c.steps){
    evolve<false><<<(N+255)/256,256>>>(c.m,c.n,u,p,src,t,nullptr);swap(u,p);
   }
  }
  OK(cudaGetLastError());OK(cudaDeviceSynchronize());cerr<<id<<" completed\n";cout.flush();
  for(double*t:{u,p,src,bu,bp,bs})OK(cudaFree(t));
  OK(cudaFree(part));OK(cudaFree(out));OK(cudaFree(sig));OK(cudaFree(track));
 }
}
