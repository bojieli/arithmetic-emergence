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
 int x=j%m,y=j/m%m,w=j/(m*m),W=w>c.n/2?w-c.n:w;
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
__global__ void collapse(Row*parts,Row*out,int nb){
 int j=threadIdx.x,w=blockIdx.x;
 for(int k=0;k<8;k++){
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
   double diff=(c.r<0?s:1.)*(u[idx]-s*B[t+1]),angle=2*pi*k/5;
   re+=a*diff*cos(angle);
   // For a neutral real wave use centered velocity, from the same local recurrence.
   if(c.r)im-=a*diff*sin(angle);
   else{
    int aa=c.m*5,b=aa*c.m,N=b*c.n,h=x%5;
    int offsets[12]={x==c.m-1?5-aa:5,x?-5:aa-5,aa+(k+h)%5-k,b-aa+(k+5-h)%5-k,w==c.n-1?b-N:b,w?-b:N-b,
     x>=c.m-5?25-aa:25,x<5?aa-25:-25,5*aa,b-5*aa,w>=c.n-5?5*b-N:5*b,w<5?N-5*b:-5*b};
    double lap=0;
    for(int d=0;d<12;d++)lap+=(d<6?K:1.)*(u[idx+offsets[d]]-u[idx]);
    double next=advance(u[idx],p[idx],acc(u[idx],lap));
    im+=a*((next-s*B[t+2])-(p[idx]-s*B[t]))/(2*dt*c.omega);
   }
  }
 }
 double f=(c.r?.4:.2)/norm;
 out[w]=make_double2(f*re,f*im);
}
__global__ void counter_moments(Config c,const double *u,const double *p,Row *parts){
 int w=blockIdx.y,m=c.m;
 int j=blockIdx.x*256+threadIdx.x;
 Row result={};
 if(j<m*m){
  int x=j%m,y=j/m,dx=min(x,m-x),dy=min(y,m-y),a=5*(w*m*m+j);
  double rho2=.04*(dx*dx+dy*dy);
  double r=0.,im=0.,pair=0.,rp=0.,ip=0.;
  for(int k=0;k<5;k++){
   for(int l=0;l<k;l++){double d=u[a+k]-u[a+l];pair+=.2*d*d;}
   double d=u[a+k]-u[a];
   rp+=(p[a+k]-p[a])*cos(2*pi*k/5);ip+=(p[a+k]-p[a])*sin(2*pi*k/5);
   r+=d*cos(2*pi*k/5);im+=d*sin(2*pi*k/5);
  }
  result.f[0]=pair;
  result.f[1]=pair*pair;
  result.f[2]=pair*rho2;
  result.f[3]=rho2<=4*c.width*c.width+1.e-10?pair:0.;
  result.f[4]=.4*(r*r+im*im);
  result.f[6]=.16*(im*rp-r*ip)/dt;
  result.f[7]=rho2<=4*c.width*c.width+1.e-10?result.f[6]:0.;
  result.f[5]=rho2<=c.width*c.width+1.e-10?pair:0.;
 }
 for(int k=0;k<8;k++){
  double val=reduce(result.f[k]);
  if(!threadIdx.x)parts[w*gridDim.x+blockIdx.x].f[k]=val;
 }
}

__device__ double clip3(double a){double t=fmin(1.,fmax(0.,a));return t*t*t;}
__global__ void damp(Config c,double*u,double*p,double*B,int tick,int mode,double last){
 int j=blockIdx.x*256+threadIdx.x;
 if(j>=c.m*c.m*c.n)return;
 int x=j%c.m,y=j/c.m%c.m,w=j/(c.m*c.m);
 int dx=min(x,c.m-x),dy=min(y,c.m-y);
 double r=.2*sqrt(double(dx*dx+dy*dy));
 double z=abs(.2*remainder(w-last,double(c.n)));
 double b=mode==3?clip3((r-40)/9)+clip3((z-70)/28):clip3((r-20)/28)+clip3((z-39)/51);
 bool cut=mode==2&&tick==7232;
 if(!b&&!cut)return;
 double m=exp(-.02*b);
 if(cut)m*=.5+.5*cos(pi*fmin(1.,fmax(0.,fmax(r,z)/c.width-1.5)));
 if(m==1.)return;
 double sign=(x+y+w)%2?-1.:1.;
 double q0=B[tick+1]*sign,p0=B[tick]*sign;
 for(int k=5*j;k<5*j+5;k++){
   u[k]=q0+m*(u[k]-q0);p[k]=p0+m*(p[k]-p0);
 }
}
__global__ void torque(Config c,const double*u,double*out){
 int w=blockIdx.x;
 double total=0;
 for(int j=threadIdx.x;j<191*191;j+=256){
  int x=j%191-95,y=j/191-95;
  if(x*x+y*y>95*95)continue;
  int index=5*((w*c.m+(y+c.m)%c.m)*c.m+(x+c.m)%c.m);
  double r=0,im=0,fr=0,fi=0;
  double f0=acc(u[index],0.);
  #pragma unroll
  for(int k=1;k<5;k++){
    double a=cos(2*pi*k/5),b=sin(2*pi*k/5);
    double q=u[index+k],f=acc(q,0.);
    r+=a*(q-u[index]);im+=b*(q-u[index]);
    fr+=a*(f-f0);fi+=b*(f-f0);
  }
  total+=-.16*.2*(im*fr-r*fi);
 }
 double v=reduce(total);
 if(!threadIdx.x)out[w]=.008*v;
}
__global__ void profile(Config c,const double*u,int mid,double*out){
 int i=blockIdx.x,x0=(i%19)*10-95,y0=(i/19%19)*10-95,w0=(i/361)*10-95+mid;
 double total=0.;
 for(int j=threadIdx.x;j<1000;j+=256){
  int x=(x0+j%10+c.m)%c.m,y=(y0+j/10%10+c.m)%c.m,w=(w0+j/100+c.n)%c.n;
  int a=5*((w*c.m+y)*c.m+x);
  double sum=0,sum2=0;
  for(int k=1;k<5;k++){
   double d=u[a+k]-u[a];sum+=d;sum2+=d*d;
  }
  total+=sum2-.2*sum*sum;
 }
 double v=reduce(total);
 if(!threadIdx.x)out[i]=.008*v;
}

constexpr int side=191, cellCount=side*side*side,nparts=(cellCount+255)/256;
struct Cell{double v[10];};
struct Summary{double v[11];};
// First 5 entries of the summary give full cross correlations, 5 and 6 norms,
// 7 and 8 real and imaginary first-harmonic cross terms, 9 and 10 harmonic norms.
__global__ void fidelity(Config c,const double *u,const double *p,const double*B,int t,int mid,Cell *cells,Summary *parts){
 int i=blockIdx.x*256+threadIdx.x;
 Summary res={};
 int xx=i%side-95,yy=i/side%side-95,ww=i/side/side-95;
 if(i<cellCount&&xx*xx+yy*yy<=95*95){
   int x=(xx+c.m)%c.m,y=(yy+c.m)%c.m,w=(ww+mid+c.n)%c.n;
   int a=5*((w*c.m+y)*c.m+x);
   double sign=(x+y+w)%2?-1.:1.;
   Cell curr;
   #pragma unroll
   for(int k=0;k<5;k++){
    curr.v[k]=sign*u[a+k]-B[t+1];
    curr.v[k+5]=sign*p[a+k]-B[t+2];
   }
   if(t==7232)cells[i]=curr;
   Cell base=cells[i];
   #pragma unroll
   for(int z=0;z<=5;z+=5){
    double r=0,h=0,b=0,g=0;
    #pragma unroll
    for(int k=0;k<5;k++){
     double cc=cos(2*pi*k/5),ss=-sin(2*pi*k/5);
     double v=curr.v[k+z],d=base.v[k+z];
     #pragma unroll
     for(int j=0;j<5;j++)res.v[j]+=d*curr.v[(k+j)%5+z];
     res.v[5]+=d*d;res.v[6]+=v*v;
     r+=d*cc;h+=d*ss;b+=v*cc;g+=v*ss;
    }
    res.v[7]+=r*b+h*g;res.v[8]+=r*g-h*b;
    res.v[9]+=r*r+h*h;res.v[10]+=b*b+g*g;
   }
 }
 for(int j=0;j<11;j++){
  double v=reduce(res.v[j]);if(!threadIdx.x)parts[blockIdx.x].v[j]=v;
 }
}

__device__ double2 mode(const double *u,int a){
 double r=0,s=0;
 #pragma unroll
 for(int k=1;k<5;k++){
  double v=u[a+k]-u[a];r+=v*cos(2*pi*k/5);s-=v*sin(2*pi*k/5);
 }
 return make_double2(r,s);
}
__global__ void gradient(Config c,const double *u,int mid,Summary *out){
 int i=blockIdx.x*256+threadIdx.x;
 int xx=i%side-95,yy=i/side%side-95,ww=i/side/side-95;
 double sums[5]={};
 if(i<cellCount&&xx*xx+yy*yy<=95*95){
  int x=(xx+c.m)%c.m,y=(yy+c.m)%c.m,w=(ww+mid+c.n)%c.n;
  int a=5*((w*c.m+y)*c.m+x);
  auto z=mode(u,a);sums[4]=z.x*z.x+z.y*z.y;
  for(int j=0;j<2;j++){
   int d=j?5:1;
   auto b=mode(u,a+((w+d)%c.n-w)*c.m*c.m*5);
   sums[2*j]=-z.x*b.x-z.y*b.y;
   sums[2*j+1]=z.y*b.x-z.x*b.y;
  }
 }
 for(int k=0;k<5;k++){
  double v=reduce(sums[k]);if(!threadIdx.x)out[blockIdx.x].v[k]=v;
 }
}

__global__ void slices(Config c,const double*u,const double*p,int mid,const Cell*cells,Summary *out){
 int ww=blockIdx.x;
 double rr=0.,ii=0.;
 for(int j=threadIdx.x;j<side*side;j+=256){
   int xx=j%side-95,yy=j/side-95;
   if(xx*xx+yy*yy>95*95)continue;
   int x=(xx+c.m)%c.m,y=(yy+c.m)%c.m,w=(ww-95+mid+c.n)%c.n;
   int a=5*((w*c.m+y)*c.m+x);
   double sign=(x+y+w)%2?-1.:1.;
   Cell base=cells[ww*side*side+j];
   #pragma unroll
   for(int z=0;z<=5;z+=5){
     auto v=mode(z?p:u,a);
     double r=0,i=0;
     #pragma unroll
     for(int k=0;k<5;k++){
       double d=base.v[z+k]-base.v[z];r+=d*cos(2*pi*k/5);i-=d*sin(2*pi*k/5);
     }
     rr+=sign*(r*v.x+i*v.y);ii+=sign*(r*v.y-i*v.x);
   }
 }
 double x=reduce(rr),y=reduce(ii);
 if(!threadIdx.x){out[ww].v[0]=x;out[ww].v[1]=y;}
}

struct Modes{double v[11];};
__device__ double2 harmonic2(const double*u,int a){
 double r=0,i=0;
 #pragma unroll
 for(int k=1;k<5;k++){
   double d=.4*(u[a+k]-u[a]);
   r+=d*cos(4*pi*k/5);i-=d*sin(4*pi*k/5);
 }
 return make_double2(r,i);
}
__global__ void modes(Config c,const double*u,const double*p,const double*B,int t,Modes*out){
 int m=c.m,w=blockIdx.x;
 Modes s={};
 for(int j=threadIdx.x;j<m*m;j+=256){
  int x=j%m,y=j/m,dx=min(x,m-x),dy=min(y,m-y);
  int a=5*(w*m*m+j),b=5*(((w+1)%c.n)*m*m+j);
  int jminus=5*((w+c.n-1)%c.n*m*m+j);
  double sign=(x+y+w)%2?-1.:1.;
  double bu=sign*B[t+1],bp=sign*B[t];
  double um=0,pm=0,du=0,dp=0,all=0,ur=0,ui=0,pr=0,pi0=0,dr=0,di=0,hr=0,hi=0;
  #pragma unroll
  for(int k=0;k<5;k++){
    double U=u[a+k]-bu,P=p[a+k]-bp;
    double D=u[b+k]-u[jminus+k],E=p[b+k]-p[jminus+k];
    all+=U*E-P*D;um+=U;pm+=P;du+=D;dp+=E;
    double cc=cos(2*pi*k/5),ss=sin(2*pi*k/5);
    ur+=U*cc;ui+=U*ss;pr+=P*cc;pi0+=P*ss;
    dr+=D*cc;di+=D*ss;hr+=E*cc;hi+=E*ss;
  }
  double neutral=.2*(um*dp-pm*du)/(4*dt);
  double first=.4*(ur*hr+ui*hi-pr*dr-pi0*di)/(4*dt);
  s.v[6]+=all/(4*dt);s.v[7]+=neutral;s.v[8]+=first;
  if(dx*dx+dy*dy<=95*95){s.v[9]+=neutral;s.v[10]+=first;}
  auto z=harmonic2(u,a),q=harmonic2(p,a);
  double M=2.5*(z.x*z.x+z.y*z.y);
  double J=(z.x*q.y-z.y*q.x)/dt;
  s.v[0]+=M;s.v[1]+=J;
  if(dx*dx+dy*dy<=95*95){
   auto h=harmonic2(u,b);
   s.v[2]+=M;s.v[3]+=J;
   s.v[4]-=z.x*h.x+z.y*h.y;s.v[5]-=z.x*h.y-z.y*h.x;
  }
 }
 for(int j=0;j<11;j++){
  double v=reduce(s.v[j]);if(!threadIdx.x)out[w].v[j]=v;
 }
}

__global__ void torque2(Config c,const double*u,double*out){
 int w=blockIdx.x;
 double total=0;
 for(int j=threadIdx.x;j<191*191;j+=256){
  int x=j%191-95,y=j/191-95;
  if(x*x+y*y>95*95)continue;
  int index=5*((w*c.m+(y+c.m)%c.m)*c.m+(x+c.m)%c.m);
  double r=0,im=0,fr=0,fi=0;
  double f0=acc(u[index],0.);
  #pragma unroll
  for(int k=1;k<5;k++){
    double a=cos(4*pi*k/5),b=sin(4*pi*k/5);
    double q=u[index+k],f=acc(q,0.);
    r+=a*(q-u[index]);im+=b*(q-u[index]);
    fr+=a*(f-f0);fi+=b*(f-f0);
  }
  total+=-.16*.2*(im*fr-r*fi);
 }
 double v=reduce(total);
 if(!threadIdx.x)out[w]=.008*v;
}

int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 cout<<setprecision(17);
 Config c;int id;
 while(cin>>id>>c.m>>c.n>>c.steps>>c.r>>c.width>>c.q>>c.eps>>c.v>>c.omega>>c.a>>c.b){
  for(double &v:c.cell)cin>>v;
  int N=5*c.m*c.m*c.n,nb=(5*c.m*c.m+255)/256;
  if(N<0||c.m%10||c.n%10)return 3;
  Row *part,*out;double *u,*p,*B;double2*sig;
  OK(cudaMalloc(&u,8ULL*N));OK(cudaMalloc(&p,8ULL*N));
  OK(cudaMalloc(&B,8ULL*(c.steps+3)));
  OK(cudaMalloc(&part,sizeof(Row)*nb*c.n));OK(cudaMalloc(&out,sizeof(Row)*c.n));
  OK(cudaMalloc(&sig,sizeof(double2)*c.n));
  vacuum<<<1,1>>>(B,c.steps);
  init<<<(N/5+255)/256,256>>>(c,u,p);
  vector<Row> y(c.n),M(c.n);vector<double2> z(c.n);
  vector<double>vac(c.steps+3);
  OK(cudaMemcpy(vac.data(),B,8*vac.size(),cudaMemcpyDeviceToHost));
  constexpr int cells=19*19*19;
  double *grid,*source;
  OK(cudaMalloc(&grid,cells*sizeof(double)));
  OK(cudaMalloc(&source,8*c.n*sizeof(double)));
  vector<double> hist(cells),reference(cells),cell0(cells),G(8*c.n);
  Cell *cellsGPU;
  Summary *sumsGPU;
  OK(cudaMalloc(&cellsGPU,cellCount*sizeof(Cell)));
  OK(cudaMalloc(&sumsGPU,nparts*sizeof(Summary)));
  vector<Summary> sums(nparts);
  double *source2; Modes *bands;
  OK(cudaMalloc(&source2,8*c.n*sizeof(double)));
  OK(cudaMalloc(&bands,c.n*sizeof(Modes)));
  vector<Modes> H(c.n); vector<double>H2(8*c.n);
  double last=0;
  for(int t=0;t<=c.steps;t++){
   // All launches are periodic without interventions.
   if(t&&t%8==0)OK(cudaMemcpy(G.data(),source,G.size()*8,cudaMemcpyDeviceToHost));
   if(t&&t%8==0)OK(cudaMemcpy(H2.data(),source2,H2.size()*8,cudaMemcpyDeviceToHost));
   if(t<c.steps)torque2<<<c.n,256>>>(c,u,source2+(t%8)*c.n);
   if(t%8==0){
    modes<<<c.n,256>>>(c,u,p,B,t,bands);
    OK(cudaMemcpy(H.data(),bands,H.size()*sizeof(Modes),cudaMemcpyDeviceToHost));
   }
   if(t<c.steps)torque<<<c.n,256>>>(c,u,source+(t%8)*c.n);
   if(t%8==0){
    int nblocks=(c.m*c.m+255)/256;
    counter_moments<<<dim3(nblocks,c.n),256>>>(c,u,p,part);
    collapse<<<c.n,256>>>(part,out,nblocks);
    OK(cudaMemcpy(M.data(),out,sizeof(Row)*c.n,cudaMemcpyDeviceToHost));
    observe<<<(c.n+255)/256,256>>>(c,u,p,B,t,sig);
    evolve<true><<<dim3(nb,c.n),256>>>(c.m,c.n,u,p,B,t,part);
    collapse<<<c.n,256>>>(part,out,nb);
    OK(cudaMemcpy(y.data(),out,sizeof(Row)*c.n,cudaMemcpyDeviceToHost));
    OK(cudaMemcpy(z.data(),sig,sizeof(double2)*c.n,cudaMemcpyDeviceToHost));
    double cs=0,sn=0;
    Row total={};
    for(int w=0;w<c.n;w++){
     cs+=cos(2*pi*w/c.n)*y[w].f[0];sn+=sin(2*pi*w/c.n)*y[w].f[0];
     for(int j=0;j<8;j++)total.f[j]+=y[w].f[j];
    }
    double ss=0,cc=0;Row moments={};
    for(int w=0;w<c.n;w++){
     ss+=sin(2*pi*w/c.n)*M[w].f[0];cc+=cos(2*pi*w/c.n)*M[w].f[0];
     for(int k=0;k<5;k++)moments.f[k]+=M[w].f[k];
    }
    if(!isfinite(moments.f[0])||!isfinite(total.f[0])||!isfinite(moments.f[1])){
     cout<<"failed "<<id<<" "<<t<<"\n";break;
    }
    double center=c.n*atan2(ss,cc)/(2*pi),var=0;
    double action=0.,local_action=0.;
    moments.f[3]=0.;
    for(int w=0;w<c.n;w++){
     double d=.2*remainder(w-center,double(c.n));
     if(abs(d)<=2*c.width+1.e-10)moments.f[3]+=M[w].f[3];
     action+=M[w].f[6];if(abs(d)<=2*c.width+1.e-10)local_action+=M[w].f[7];
     moments.f[5]+=d*d*M[w].f[0];
     if(abs(d)<=c.width+1.e-10)moments.f[7]+=M[w].f[5];
    }
    moments.f[6]=hypot(ss,cc);
    total.f[3]=total.f[4]=total.f[5]=0;
    for(int w=0;w<c.n;w++){
     double d=.2*remainder(w-center,double(c.n));
     var+=d*d*y[w].f[0];
     if(abs(d)<=16+1.e-10)for(int j=3;j<=5;j++)total.f[j]+=y[w].f[j];
    }
    double re=0,im=0;
    int m=floor(center);double f=center-m;
    for(int j=-1;j<=2;j++){
     double h=1;
     for(int k=-1;k<=2;k++)if(k!=j)h*=(f-k)/(j-k);
     auto a=z[(m+j+c.n)%c.n];re+=a.x*h;im+=a.y*h;
    }
    if(t>=7232){
     int mid=floor(center+.5);
     fidelity<<<nparts,256>>>(c,u,p,B,t,mid,cellsGPU,sumsGPU);
     OK(cudaMemcpy(sums.data(),sumsGPU,nparts*sizeof(Summary),cudaMemcpyDeviceToHost));
     Summary totalF={};
     for(auto &r:sums)for(int k=0;k<11;k++)totalF.v[k]+=r.v[k];
     cout<<"corr "<<t<<" "<<mid;
     for(auto q:totalF.v)cout<<" "<<q;
     cout<<"\n";
    }
    {
     int mid=floor(center+.5);
     gradient<<<nparts,256>>>(c,u,mid,sumsGPU);
     OK(cudaMemcpy(sums.data(),sumsGPU,nparts*sizeof(Summary),cudaMemcpyDeviceToHost));
     Summary totalF={};
     for(auto &r:sums)for(int k=0;k<5;k++)totalF.v[k]+=r.v[k];
     cout<<"gradient "<<t;
     for(int j=0;j<5;j++)cout<<" "<<totalF.v[j];
     cout<<"\n";
    }
    if(t>=7232){
     int mid=floor(center+.5);
     slices<<<side,256>>>(c,u,p,mid,cellsGPU,sumsGPU);
     OK(cudaMemcpy(sums.data(),sumsGPU,side*sizeof(Summary),cudaMemcpyDeviceToHost));
     cout<<"slices "<<t;
     for(int j=0;j<side;j++)cout<<" "<<sums[j].v[0]<<" "<<sums[j].v[1];
     cout<<"\n";
    }
    double integrated=0;
    if(t)for(int k=0;k<8;k++){
      double pos=last+remainder(center-last,double(c.n))*k/8;
      for(int w=0;w<c.n;w++)if(abs(.2*remainder(w-pos,double(c.n)))<=19.+1e-10)integrated+=G[k*c.n+w];
    }
    double integrated2=0;
    if(t)for(int k=0;k<8;k++){
      double pos=last+remainder(center-last,double(c.n))*k/8;
      for(int w=0;w<c.n;w++)if(abs(.2*remainder(w-pos,double(c.n)))<=19.+1e-10)integrated2+=H2[k*c.n+w];
    }
    double c1=0,s1=0,c2=0,s2=0;Modes sum={};
    for(int w=0;w<c.n;w++){
     bool inside=abs(.2*remainder(w-center,double(c.n)))<=19.+1e-10;
     for(int j=0;j<11;j++)if(j<2||(j>=6&&j<9)||inside)sum.v[j]+=H[w].v[j];
     double r=cos(2*pi*w/c.n),g=sin(2*pi*w/c.n);
     c1+=r*M[w].f[4];s1+=g*M[w].f[4];
     c2+=r*H[w].v[0];s2+=g*H[w].v[0];
    }
    cout<<"bands "<<t<<" "<<integrated2;
    for(int j=0;j<6;j++)cout<<" "<<.008*sum.v[j];
    cout<<" "<<c.n*.2*atan2(s1,c1)/(2*pi)<<" "<<c.n*.2*atan2(s2,c2)/(2*pi);
    cout<<" "<<hypot(c1,s1)/moments.f[4]<<" "<<hypot(c2,s2)/sum.v[0]<<"\n";
    cout<<"momentum "<<t;
    for(int j=6;j<11;j++)cout<<" "<<.008*sum.v[j];
    cout<<"\n";
    last=center;
    profile<<<cells,256>>>(c,u,(int)floor(center+1.),grid);
    OK(cudaMemcpy(hist.data(),grid,cells*8,cudaMemcpyDeviceToHost));
    if(!t){cell0=hist;reference=hist;}
    if(t==7232)reference=hist;
    double bh=0.,b0=0.,mass=0.,base=0.,first=0.;
    for(int j=0;j<cells;j++){
      mass+=hist[j];base+=reference[j];first+=cell0[j];
      bh+=sqrt(hist[j]*reference[j]);b0+=sqrt(hist[j]*cell0[j]);
    }
    bh/=sqrt(mass*base);b0/=sqrt(mass*first);
    if(t%3616==0){
      cout<<"profile "<<t;
      for(double v:hist)cout<<" "<<v;
      cout<<"\n";
    }
    cout<<id<<" "<<t<<" "<<vac[t+1]<<" "<<.2*center<<" "<<re<<" "<<im;
    for(auto v:total.f)cout<<" "<<v*.008;
    cout<<" "<<var*.008<<" "<<hypot(cs,sn)*.008;
    for(int k=0;k<8;k++)cout<<" "<<moments.f[k]*.008;
    cout<<" "<<action*.008<<" "<<local_action*.008<<" "<<integrated<<" "<<mass<<" "<<bh<<" "<<b0<<"\n";
   }else evolve<false><<<(N+255)/256,256>>>(c.m,c.n,u,p,B,t,part);
   swap(u,p);
  }
  OK(cudaGetLastError());OK(cudaDeviceSynchronize());
  cerr<<id<<" completed\n";cout.flush();
  OK(cudaFree(cellsGPU));OK(cudaFree(sumsGPU));
  OK(cudaFree(source2));OK(cudaFree(bands));
  OK(cudaFree(grid));OK(cudaFree(source));
  for(double*v:{u,p,B})OK(cudaFree(v));
  OK(cudaFree(part));OK(cudaFree(out));OK(cudaFree(sig));
 }
}
