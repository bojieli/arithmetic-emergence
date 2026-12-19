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
struct Law{double scale,r,delta,ga,gb;int square;};
__constant__ Law law;
struct Config{int m,n,steps,r; double width,q,eps,v,omega,a,b,cell[5];};
struct Row{double f[8];};
__device__ double acc(double u,double lap){
 return lap+u*(-1+.1*log(fmax(1.e-100,u*u)));
}
__device__ double V(double u){return .5*u*u*(1.1-.1*log(fmax(1.e-100,u*u)));}
__device__ double advance(double u,double p,double a){return 2*u-p+(law.delta==.2?.04:law.delta*law.delta)*a;}
__global__ void vacuum(double*B,int steps){
 B[1]=A;B[0]=A+.5*law.delta*(law.delta-dt)*acc(A,-12*(1+K)*A);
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
  result.f[6]=.16*(im*rp-r*ip)/law.delta;
  result.f[7]=rho2<=4*c.width*c.width+1.e-10?result.f[6]:0.;
  result.f[5]=rho2<=c.width*c.width+1.e-10?pair:0.;
 }
 for(int k=0;k<8;k++){
  double val=reduce(result.f[k]);
  if(!threadIdx.x)parts[w*gridDim.x+blockIdx.x].f[k]=val;
 }
}

constexpr double C0=12*(1+K);
__device__ void edges(int i,int m,int n,int*o){
 int a=m*5,b=a*m,N=n*b,j=i/5,x=j%m,y=j/m%m,w=j/(m*m),z=i%5,h=x%5;
 o[0]=x==m-1?5-a:5;o[1]=x?-5:a-5;o[2]=(y==m-1?a-b:a)+(z+h)%5-z;o[3]=(y?-a:b-a)+(z+5-h)%5-z;
 o[4]=w==n-1?b-N:b;o[5]=w?-b:N-b;
 o[6]=x>=m-5?25-a:25;o[7]=x<5?a-25:-25;o[8]=y>=m-5?5*a-b:5*a;o[9]=y<5?b-5*a:-5*a;
 o[10]=w>=n-5?5*b-N:5*b;o[11]=w<5?N-5*b:-5*b;
}
__device__ double mean5(const double*x){
 return x[0]+.2*((x[1]-x[0])+(x[2]-x[0])+(x[3]-x[0])+(x[4]-x[0]));
}
__global__ void prepare(Config c,const double*u,double*lap){
 int i=blockIdx.x*256+threadIdx.x;if(i>=5*c.m*c.m*c.n)return;
 int o[12];edges(i,c.m,c.n,o);double f=0,q=u[i];
 #pragma unroll
 for(int k=0;k<12;k++)f+=(k<6?K:1.)*(u[i+o[k]]-q);
 lap[i]=f;
}
__global__ void fields(Config c,const double*u,double*prev,const double*lap,double*SW,double*M,double gam){
 int j=blockIdx.x*256+threadIdx.x;if(j>=c.m*c.m*c.n)return;
 int i=5*j;
 double U=mean5(u+i),D=mean5(lap+i),S=U+D/C0,v=0;
 #pragma unroll
 for(int k=0;k<5;k++){
    double w=u[i+k]-U,Lw=D-lap[i+k];
    v+=w*Lw;
    SW[i+k]=S*w;
    double f=acc(u[i+k],lap[i+k])+law.gb*S*Lw;
    if(law.r>0)prev[i+k]=u[i+k]+law.r*(prev[i+k]-u[i+k])+law.scale*f;
    else prev[i+k]=2*u[i+k]-prev[i+k]+law.scale*f;
 }
 M[j]=.2*v;
}
__global__ void squareupdate(Config c,const double*u,double*prev,const double*lap,const double*SW,double*M,double gam){
 int j=blockIdx.x*256+threadIdx.x;if(j>=c.m*c.m*c.n)return;
 int i=5*j;
 double U=mean5(u+i),S=U+mean5(lap+i)/C0,v=0;
 for(int k=0;k<5;k++){
   int o[12];edges(i+k,c.m,c.n,o);
   double ls=0,x=SW[i+k];
   #pragma unroll
   for(int t=0;t<12;t++)ls+=(t<6?K:1.)*(x-SW[i+k+o[t]]);
   v+=(u[i+k]-U)*ls;
   prev[i+k]-=law.scale*gam*gam*S*ls;
 }
 M[j]-=gam*.2*v;
}
__global__ void finish(Config c,double*prev,const double*SW,const double*M,double gam){
 int i=blockIdx.x*256+threadIdx.x;if(i>=5*c.m*c.m*c.n)return;
 int o[12];edges(i,c.m,c.n,o);
 double s=SW[i],m=M[i/5],ls=0,lm=0;
 #pragma unroll
 for(int k=0;k<12;k++){
   ls+=(k<6?K:1.)*(s-SW[i+o[k]]);
   lm+=(k<6?K:1.)*(m-M[(i+o[k])/5]);
 }
 prev[i]+=law.scale*(law.ga*(m-lm/C0)+law.gb*ls);
}
__device__ double maximum(double a){
 __shared__ double s[8];int j=threadIdx.x;
 for(int k=16;k;k/=2)a=fmax(a,__shfl_down_sync(0xffffffff,a,k));
 if(!(j%32))s[j/32]=a;
 __syncthreads();
 double b=j<8?s[j]:0.;
 if(j<32)for(int k=16;k;k/=2)b=fmax(b,__shfl_down_sync(0xffffffff,b,k));
 __syncthreads();return b;
}
__global__ void neutral(Config c,const double*u,const double*lap,const double*B,int tick,Row*parts){
 int w=blockIdx.y,m=c.m,j=blockIdx.x*256+threadIdx.x;
 Row row={};
 if(j<m*m){
  int i=5*(w*m*m+j),x=j%m,y=j/m;
  double U=mean5(u+i),d=mean5(lap+i),S=U+d/C0,bg=(x+y+w)%2?-B[tick+1]:B[tick+1],M=0,pk=0;
  for(int k=0;k<5;k++){M+=(u[i+k]-U)*(d-lap[i+k]);pk=fmax(pk,fabs(u[i+k]));}
  row.f[0]=U-bg;row.f[1]=(U-bg)*(U-bg);row.f[2]=.2*M;double t1=-100,t2=-100;
  for(int k=0;k<5;k++){
    double dval=-.8+.1*log(fmax(1.e-100,u[i+k]*u[i+k]));
    if(dval>t1){t2=t1;t1=dval;}else t2=fmax(dval,t2);
  }
  double factor=law.square?(1-law.gb*S)*(1-law.gb*S):1.-2*law.gb*S;
  row.f[3]=fmax(0.,.5*(t1+t2-C0*factor));
  row.f[4]=fabs(U-bg);row.f[5]=pk;row.f[6]=S;row.f[7]=-S;
 }
 for(int k=0;k<8;k++){
   double val=k<3?reduce(row.f[k]):maximum(row.f[k]);
   if(threadIdx.x==0)parts[w*gridDim.x+blockIdx.x].f[k]=val;
 }
}
__global__ void join(Row*parts,Row*out,int nb){
 int w=blockIdx.x;
 for(int k=0;k<8;k++){
   double v=0;
   for(int i=threadIdx.x;i<nb;i+=256)v=k<3?v+parts[w*nb+i].f[k]:fmax(v,parts[w*nb+i].f[k]);
   double val=k<3?reduce(v):maximum(v);
   if(threadIdx.x==0)out[w].f[k]=val;
 }
}
int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 cout<<setprecision(17);
 Config c;int id,divisor,variant;double gam;
 while(cin>>id>>gam>>divisor>>variant>>c.m>>c.n>>c.steps>>c.r>>c.width>>c.q>>c.eps>>c.v>>c.omega>>c.a>>c.b){
  for(double &v:c.cell)cin>>v;
  if(5LL*c.m*c.m*c.n>2147483200||c.m%10||c.n%10||c.r!=-1)return 3;
  int N=5*c.m*c.m*c.n,nb=(c.m*c.m+255)/256;
  Row *part,*out;double *u,*p,*B,*lap,*SW,*M;double2*sig;
  for(double**d:{&u,&p,&lap,&SW})OK(cudaMalloc(d,8ULL*N));
  OK(cudaMalloc(&M,8ULL*(N/5)));OK(cudaMalloc(&B,8ULL*(c.steps+3)));
  OK(cudaMalloc(&part,sizeof(Row)*nb*c.n));OK(cudaMalloc(&out,sizeof(Row)*c.n));
  OK(cudaMalloc(&sig,sizeof(double2)*c.n));
  double d=dt/divisor;
  Law law0{divisor==1?.04:d*d,0,d,variant==2?0.:gam,variant==1?0.:gam,variant==3};
  OK(cudaMemcpyToSymbol(law,&law0,sizeof(Law)));
  vacuum<<<1,1>>>(B,c.steps);
  init<<<(N/5+255)/256,256>>>(c,u,p);
  if(divisor!=1){
    Law lp=law0;lp.scale=.5*d*(d-dt);lp.r=d/dt;
    OK(cudaMemcpyToSymbol(law,&lp,sizeof(Law)));
    prepare<<<(N+255)/256,256>>>(c,u,lap);
    fields<<<(N/5+255)/256,256>>>(c,u,p,lap,SW,M,gam);
    if(variant==3)squareupdate<<<(N/5+255)/256,256>>>(c,u,p,lap,SW,M,gam);
    if(gam!=0.)finish<<<(N+255)/256,256>>>(c,p,SW,M,gam);
    OK(cudaMemcpyToSymbol(law,&law0,sizeof(Law)));
  }
  vector<Row> y(c.n),R(c.n);vector<double2> z(c.n);
  for(int t=0;t<=c.steps;t++){
   prepare<<<(N+255)/256,256>>>(c,u,lap);
   if(c.steps<=640||t<=128||t%8==0||t==c.steps){
    counter_moments<<<dim3(nb,c.n),256>>>(c,u,p,part);
    collapse<<<c.n,256>>>(part,out,nb);
    OK(cudaMemcpy(R.data(),out,sizeof(Row)*c.n,cudaMemcpyDeviceToHost));
    observe<<<(c.n+255)/256,256>>>(c,u,p,B,t,sig);
    neutral<<<dim3(nb,c.n),256>>>(c,u,lap,B,t,part);
    join<<<c.n,256>>>(part,out,nb);
    OK(cudaMemcpy(y.data(),out,sizeof(Row)*c.n,cudaMemcpyDeviceToHost));
    OK(cudaMemcpy(z.data(),sig,sizeof(double2)*c.n,cudaMemcpyDeviceToHost));
    double ss=0,cc=0;Row moments={},neutralrow={};
    for(int w=0;w<c.n;w++){
     ss+=sin(2*pi*w/c.n)*R[w].f[0];cc+=cos(2*pi*w/c.n)*R[w].f[0];
     for(int k=0;k<5;k++)moments.f[k]+=R[w].f[k];
     for(int k=0;k<8;k++)neutralrow.f[k]=k<3?neutralrow.f[k]+y[w].f[k]:max(neutralrow.f[k],y[w].f[k]);
    }
    if(!isfinite(moments.f[0])||!isfinite(moments.f[1])||!isfinite(neutralrow.f[1])){
      cout<<"failed "<<id<<" "<<t<<endl;break;
    }
    double center=c.n*atan2(ss,cc)/(2*pi),action=0.,local=0.;
    moments.f[3]=0.;
    for(int w=0;w<c.n;w++){
     double d=.2*remainder(w-center,double(c.n));
     if(abs(d)<=2*c.width+1.e-10)moments.f[3]+=R[w].f[3];
     action+=R[w].f[6];if(abs(d)<=2*c.width+1.e-10)local+=R[w].f[7];
     moments.f[5]+=d*d*R[w].f[0];
     if(abs(d)<=c.width+1.e-10)moments.f[7]+=R[w].f[5];
    }
    moments.f[6]=hypot(ss,cc);
    double re=0,im=0;int m=floor(center);double f=center-m;
    for(int j=-1;j<=2;j++){
     double h=1;for(int k=-1;k<=2;k++)if(k!=j)h*=(f-k)/(j-k);
     auto q=z[(m+j+c.n)%c.n];re+=q.x*h;im+=q.y*h;
    }
    cout<<id<<" "<<t<<" "<<.2*center<<" "<<re<<" "<<im;
    for(int k=0;k<8;k++)cout<<" "<<moments.f[k]*.008;
    cout<<" "<<action*.008<<" "<<local*.008;
    for(int k=0;k<8;k++)cout<<" "<<neutralrow.f[k]/(k<3?(N/5):1);
    cout<<endl;
    if(neutralrow.f[5]>1.e6)break;
   }
   if(t==c.steps)break;
   fields<<<(N/5+255)/256,256>>>(c,u,p,lap,SW,M,gam);
   if(variant==3)squareupdate<<<(N/5+255)/256,256>>>(c,u,p,lap,SW,M,gam);
   if(gam!=0.)finish<<<(N+255)/256,256>>>(c,p,SW,M,gam);
   swap(u,p);
  }
  OK(cudaGetLastError());OK(cudaDeviceSynchronize());
  cerr<<id<<" completed"<<endl;cout.flush();
  for(double*v:{u,p,B,lap,SW,M})OK(cudaFree(v));
  OK(cudaFree(part));OK(cudaFree(out));OK(cudaFree(sig));
 }
}
