#include <random>
#include <cuda_runtime.h>
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include "graph.h"
using namespace std;
#define CK(call) do{auto e=(call);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
constexpr double B=.95;
__global__ void drift(double*x,const double*p,int L,double d){
 int i=blockDim.x*blockIdx.x+threadIdx.x;
 if(i>=125&&i<L-125){i+=blockIdx.y*L;x[i]+=d*p[i];}
}
__global__ void kick(const double*x,double*p,int L,double h,double d,int ell,int full){
 int i=blockDim.x*blockIdx.x+threadIdx.x;if(i<125||i>=L-125)return;
 int j=i%125,k=i-j,b=blockIdx.y*L;
 double r=h*(i/125),u=x[i+b],X=1+u/r;
 double acc=B*(x[i+b-125]+x[i+b+125]-2*u)/(h*h);
 double a=0;
 int js[]={j,nx[j],px[j],ny[j],py[j]};
 for(int t=0;t<5;t++){
  double v=x[b+k+js[t]];
  a+=(t?1.:-4.)*v*(2+v/r);
 }
 p[i+b]+=d*(acc+X*a/16);
}
__constant__ double cs[10],sn[10];
__global__ void charge(const double*x,const double*p,double*out,int n,int L,double h,double radius){
 __shared__ double buf[7][256];
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 double q[7]={};
 if(i<(n-1)*25){
  int shell=1+i/25, k=125*shell+L*blockIdx.y, base=5*(i%25);
  double r=h*shell, weight=r<radius?1.:(r==radius?.5:0.);
  double t[5][5];
  for(int z=0;z<5;z++){
   int j=base+z;
   double u=x[k+j],lu=-4*u,lu2=-4*u*u;
   int neighbors[4]={nx[j],px[j],ny[j],py[j]};
   for(int a=0;a<4;a++){double v=x[k+neighbors[a]];lu+=v;lu2+=v*v;}
   t[0][z]=u;t[1][z]=p[k+j];
   t[2][z]=(2*u*lu+lu2)/(16*r);
   t[3][z]=u*lu2/(16*r*r);
   t[4][z]=(r==radius||r==radius-h)?.5*B*x[k+j+125]/(h*h):0.;
  }
  for(int m=0;m<2;m++){
   double re[5]={},im[5]={};
   for(int f=0;f<5;f++)for(int z=0;z<5;z++){
    re[f]+=cs[m*5+z]*t[f][z];im[f]+=sn[m*5+z]*t[f][z];
   }
   double pair[5];
   for(int f=1;f<5;f++)pair[f]=(m+1)*(im[0]*re[f]-re[0]*im[f]);
   q[0]+=pair[1];q[1]+=weight*pair[1];
   q[2]+=weight*pair[2];q[3]+=weight*pair[3];
   q[4]+=(1-weight)*pair[2];q[5]+=(1-weight)*pair[3];
   q[6]+=pair[4];
  }
 }
 int j=threadIdx.x;
 for(int f=0;f<7;f++)buf[f][j]=q[f];
 __syncthreads();
 for(int d=128;d;d/=2){
  if(j<d)for(int f=0;f<7;f++)buf[f][j]+=buf[f][j+d];
  __syncthreads();
 }
 if(!j)for(int f=0;f<7;f++)out[(blockIdx.y*7+f)*gridDim.x+blockIdx.x]=buf[f][0];
}
__global__ void reduce_charge_terms(const double *partial,double *totals,int blocks){
 __shared__ double buf[256];
 int j=threadIdx.x;
 double v=0;
 for(int i=j;i<blocks;i+=256)v+=partial[blockIdx.x*blocks+i];
 buf[j]=v;__syncthreads();
 for(int d=128;d;d/=2){if(j<d)buf[j]+=buf[j+d];__syncthreads();}
 if(!j)totals[blockIdx.x]=buf[0];
}
int main(int argc,char**argv){
 double s=atof(argv[1]),h=atof(argv[2]),dt=atof(argv[3]),W=20,A=.0512;
 int ell=atoi(argv[4]),full=atoi(argv[5]),T=30000,n=ceil((sqrt(B)*T+86*s)/h),L=125*(n+1);
 vector<double>x(2*L),p(2*L);
 mt19937_64 rng(atoi(argv[6]));normal_distribution<double> normal;
 double dis[4][125],vel[4][125];
 for(int c=0;c<4;c++)for(int j=0;j<125;j++){dis[c][j]=normal(rng);vel[c][j]=.4*normal(rng);}
 for(int c=0;c<4;c++)for(int j=0;j<25;j++){
  double a=0,b=0;
  for(int y=0;y<5;y++){a+=dis[c][25*y+j];b+=vel[c][25*y+j];}
  for(int y=0;y<5;y++){dis[c][25*y+j]-=a/5;vel[c][25*y+j]-=b/5;}
 }
 double modes[8][4][125];
 FILE *mfile=fopen("carriers.txt","r");
 if(!mfile)return 7;
 for(auto &pair:modes)for(auto &q:pair)for(double &val:q)if(fscanf(mfile,"%lf",&val)!=1)return 7;
 fclose(mfile);
 double u0,u1,tail;
 FILE* params=fopen("params.txt","r");
 if(!params||fscanf(params,"%lf%lf%lf",&u0,&u1,&tail)!=3)return 4;
 fclose(params);
 double f0=sqrt(m0*m0-(m0*m0-u0*u0)/(s*s)),f1=sqrt(m1*m1-(m1*m1-u1*u1)/(s*s));
 vector<double> tab(8193*3);
 FILE* file=fopen("profile.txt","r");
 if(!file)return 4;
 for(int k=0;k<=8192;k++){
  double t;
  if(fscanf(file,"%lf%lf%lf%lf",&t,&tab[k*3],&tab[k*3+1],&tab[k*3+2])!=4||t!=k*.125)return 4;
 }
 fclose(file);
 for(int i=1;i<=n;i++){
  double r=i*h,G=r*A*exp(-.5*r*r/(W*W)),y=r/s;
  auto interp=[&](int j){
   if(y>1024)return j==0?tail/y:0.;
   int k=clamp(int(8*y)-1,0,8189);
   double result=0;
   for(int b=0;b<4;b++){
    double v=tab[(k+b)*3+j];
    for(int c=0;c<4;c++)if(c!=b)v*=(8*y-k-c)/(b-c);
    result+=v;
   }
   return result;
  };
  double U=interp(0)/(s*s),A0=interp(1)/(s*s),A1=interp(2)/(s*s);
  if(full!=100){
   double beta=full*.01,ratio=(m1*m1+f1*f1)/(m0*m0+f0*f0);
   A0=copysign(sqrt(A0*A0+ratio*(1-beta*beta)*A1*A1),A0);
   A1*=beta;
  }
  for(int j=0;j<125;j++){
   int z=i*125+j;
   x[z]=r*(-U+A0*modes[ell][0][j]+A1*modes[ell][2][j]);p[z]=r*(A0*f0*modes[ell][1][j]+A1*f1*modes[ell][3][j]);
   for(int c=0;c<1;c++){
    double eps=.006;
    x[z+(c+1)*L]=x[z]+eps*G*dis[0][j];
    p[z+(c+1)*L]=p[z]+eps*G*vel[0][j];
   }
  }
 }
 double *a,*v;size_t bytes=x.size()*sizeof(double);
 CK(cudaMalloc(&a,bytes));CK(cudaMalloc(&v,bytes));CK(cudaMemcpy(a,x.data(),bytes,cudaMemcpyHostToDevice));CK(cudaMemcpy(v,p.data(),bytes,cudaMemcpyHostToDevice));
 dim3 grid((L+127)/128,2);
 int blocks=((n-1)*25+255)/256;
 double C[10],S[10],*sum;
 for(int m=0;m<2;m++)for(int z=0;z<5;z++){
  C[m*5+z]=cos(2*M_PI*(m+1)*z/5)/5;
  S[m*5+z]=-sin(2*M_PI*(m+1)*z/5)/5;
 }
 CK(cudaMemcpyToSymbol(cs,C,sizeof(C)));CK(cudaMemcpyToSymbol(sn,S,sizeof(S)));
 double* totals;
 CK(cudaMalloc(&sum,14*blocks*sizeof(double)));CK(cudaMalloc(&totals,14*sizeof(double)));
 double f=1/(2-cbrt(2.)),g=1-2*f;
 for(int t=0;t<=lround(T/dt);t++){
  if(t%lround(.5/dt)==0){
   for(double radius: {12.,24.,48.,96.}){
   charge<<<dim3(blocks,2),256>>>(a,v,sum,n,L,h,radius);
   reduce_charge_terms<<<14,256>>>(sum,totals,blocks);
   double row[14];
   CK(cudaMemcpy(row,totals,sizeof(row),cudaMemcpyDeviceToHost));
   for(double &value:row)value*=h/25;
   if(fwrite(row,sizeof(double),14,stdout)!=14)return 3;
   }
  }
  if(t==lround(T/dt))break;
  drift<<<grid,128>>>(a,v,L,.5*f*dt);
  kick<<<grid,128>>>(a,v,L,h,f*dt,ell,full);
  drift<<<grid,128>>>(a,v,L,.5*(f+g)*dt);
  kick<<<grid,128>>>(a,v,L,h,g*dt,ell,full);
  drift<<<grid,128>>>(a,v,L,.5*(f+g)*dt);
  kick<<<grid,128>>>(a,v,L,h,f*dt,ell,full);
  drift<<<grid,128>>>(a,v,L,.5*f*dt);
 }
}
