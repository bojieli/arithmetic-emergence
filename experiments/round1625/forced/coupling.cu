#include "response.h"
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
__global__ void drift(double*x,const double*p,int L,double d){
 int i=blockDim.x*blockIdx.x+threadIdx.x;
 if(i>=125&&i<L-125){i+=blockIdx.y*L;x[i]+=d*p[i];}
}
__global__ void kick(const double*x,double*p,int L,double h,double d,double B,int full){
 int j=threadIdx.x,i=blockIdx.x+1,k=i*125+blockIdx.y*L;
 if(j<125){
  double r=h*i,u=x[k+j],acc=B*(x[k+j-125]+x[k+j+125]-2*u)/(h*h);
  double force=0;
  int ids[]={j,nx[j],px[j],ny[j],py[j]};
  if(blockIdx.y>=3){
   int base=i*125;
   double xj=x[base+j],aj=x[base+L+j]-xj,bj=x[base+2*L+j]-xj;
   for(int t=0;t<5;t++){
    int l=base+ids[t];
    double w=x[l];
    force+=(t?1.:-4.)*mixed_force(r,xj,aj,bj,u,w,x[l+L]-w,x[l+2*L]-w,x[k+ids[t]],blockIdx.y==3);
   }
   p[k+j]+=d*(acc+force);
   return;
  }
  for(int t=0;t<5;t++){
   double v=x[k+ids[t]];
   force+=(t?1.:-4.)*v*(2+v/r);
  }
  p[k+j]+=d*(acc+(1+u/r)*force/16);
 }
}
__constant__ double cs[10],sn[10];
__global__ void charge(const double*x,const double*p,double*out,int n,int L){
 __shared__ double u[256];
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 double sum=0;
 if(i<(n-1)*25){
  int k=125+5*i+L*blockIdx.y;
  for(int m=0;m<2;m++){
   double ur=0,ui=0,pr=0,pi=0;
   for(int z=0;z<5;z++){
    int j=5*m+z;
    ur+=cs[j]*x[k+z];ui+=sn[j]*x[k+z];
    pr+=cs[j]*p[k+z];pi+=sn[j]*p[k+z];
   }
   sum+=(m+1)*(ui*pr-ur*pi);
  }
 }
 int j=threadIdx.x;u[j]=sum;__syncthreads();
 for(int d=128;d;d/=2){if(j<d)u[j]+=u[j+d];__syncthreads();}
 if(!j)out[blockIdx.y*gridDim.x+blockIdx.x]=u[0];
}
int main(int argc,char**argv){
 double s=atof(argv[1]),h=atof(argv[2]),dt=atof(argv[3]),W=20,A=.0512;
 double B=.95/(s*s),scale=sqrt(B/.95),radius=24*scale;
 int ell=atoi(argv[4]),full=atoi(argv[5]),T=4800,n=ceil((sqrt(B)*T+86*s*scale)/h),L=125*(n+1);
 vector<double>x(5*L),p(5*L);
 mt19937_64 rng(atoi(argv[6]));normal_distribution<double> normal;
 double dis[4][125],vel[4][125];
 for(int c=0;c<4;c++)for(int j=0;j<125;j++){dis[c][j]=normal(rng);vel[c][j]=.4*normal(rng);}
 for(int c=0;c<4;c++)for(int j=0;j<25;j++){
  double a=0,b=0;
  for(int y=0;y<5;y++){a+=dis[c][25*y+j];b+=vel[c][25*y+j];}
  for(int y=0;y<5;y++){dis[c][25*y+j]-=a/5;vel[c][25*y+j]-=b/5;}
 }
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
  double r=i*h,G=r*A*exp(-.5*r*r/(W*W*scale*scale)),y=r/(s*scale);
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
  for(int j=0;j<125;j++){
   int z=i*125+j;
   x[z]=r*(-U+A0*r0[j%25]+A1*r1[j%25]);p[z]=r*(A0*f0*i0[j%25]+A1*f1*i1[j%25]);
   if(!ell){
    double phi=-.5*(m0*m0+m1*m1)*A*A*sqrt(M_PI)*W*W*W*erf(r/W)/(4*B*r);
    x[z]=r*phi+G*(r0[j%25]+r1[j%25]);p[z]=G*(m0*i0[j%25]+m1*i1[j%25]);
   }
   double D=12/sqrt(11.)*pow(10./11.,5);
   double u=(r/sqrt(B)-1800.)/288.,v=(r/sqrt(B)-3000.)/144.;
   double w=max(0.,1.-u*u),b=max(0.,1.-v*v);
   double P=288.*pow(w,6)/D,V=-12*u*pow(w,5)/D;
   double Q=144.*pow(b,6)/D,R=-12*v*pow(b,5)/D;
   double early[]={0.,.02,0.,.02,-.02},late[]={0.,0.,-.02,-.02,.02};
   double base=x[z]+.006*G*dis[0][j],speed=p[z]+.006*G*vel[0][j];
   for(int c=0;c<3;c++){
    x[z+c*L]=base+sqrt(B)*(early[c]*P+late[c]*Q)/2;
    p[z+c*L]=speed+sqrt(B)*(early[c]*V+late[c]*R)/2;
   }
  }
 }
 double *a,*v;size_t bytes=x.size()*sizeof(double);
 CK(cudaMalloc(&a,bytes));CK(cudaMalloc(&v,bytes));CK(cudaMemcpy(a,x.data(),bytes,cudaMemcpyHostToDevice));CK(cudaMemcpy(v,p.data(),bytes,cudaMemcpyHostToDevice));
 dim3 grid((L+127)/128,5);
 int blocks=((n-1)*25+255)/256;
 double C[10],S[10],*sum;
 for(int m=0;m<2;m++)for(int z=0;z<5;z++){
  C[m*5+z]=cos(2*M_PI*(m+1)*z/5)/5;
  S[m*5+z]=-sin(2*M_PI*(m+1)*z/5)/5;
 }
 CK(cudaMemcpyToSymbol(cs,C,sizeof(C)));CK(cudaMemcpyToSymbol(sn,S,sizeof(S)));
 vector<double> partial(5*blocks);CK(cudaMalloc(&sum,partial.size()*sizeof(double)));
 double f=1/(2-cbrt(2.)),g=1-2*f;
 for(int t=0;t<=lround(T/dt);t++){
  if(t%lround(.5/dt)==0){
   charge<<<dim3(blocks,5),256>>>(a,v,sum,n,L);
   CK(cudaMemcpy(partial.data(),sum,partial.size()*sizeof(double),cudaMemcpyDeviceToHost));
   bool whole=t==0||t==lround(T/dt);
   int end=whole?n:int(ceil(max(24.,radius)/h))+1;
   for(int b=0;b<5;b++){
    int offset=b*L;
    size_t count=(end+1)*125*sizeof(double);
    CK(cudaMemcpy(x.data()+offset,a+offset,count,cudaMemcpyDeviceToHost));
    CK(cudaMemcpy(p.data()+offset,v+offset,count,cudaMemcpyDeviceToHost));
    double E=0,Q=0,I=0,C=0,proj[8]={};
    for(int i=1;i<end;i++){
     double r=i*h,z[125],P=0,D=0,K=0,J=0,U=0;
     double mean=0;
     for(int j=0;j<125;j++)mean+=x[offset+125*i+j]/125;
     for(int j=0;j<125;j++){
      int k=offset+125*i+j;
      double y=x[k]-mean;z[j]=y*(2*(1+mean/r)+y/r);
      double slope=(x[k+125]*i-x[k]*(i+1))/sqrt(i*(i+1.))/h;
      P+=p[k];D+=slope;K+=.5*p[k]*p[k];J+=.5*B*slope*slope;
      if(i==1){
       double w[]={r0[j%25],i0[j%25],r1[j%25],i1[j%25]};
       for(int m=0;m<4;m++){
        proj[m]+=x[k]*w[m]/(125*h);
        proj[4+m]+=p[k]*w[m]/(125*h);
       }
      }
     }
     for(int j=0;j<125;j++){
      int X=j/5%5,Y=j/25,Z=j%5;
      double dx=z[25*Y+5*((X+1)%5)+Z]-z[j],dy=z[25*((Y+1)%5)+5*X+(Z+X)%5]-z[j];
      U+=(dx*dx+dy*dy)/64;
     }
     double H=K+U-P*P/250,G=J-B*D*D/250;
     double w=clamp((24-r)/h+.5,0.,1.);
     E+=K+J+U;Q+=H+G;I+=w*H+(r<24?G:0);C+=clamp((radius-r)/h+.5,0.,1.)*H+clamp((radius-r)/h,0.,1.)*G;
    }
    double Jz=0;
    for(int k=0;k<blocks;k++)Jz+=partial[b*blocks+k];
    double row[388]={whole?E*h/125:0,whole?Q*h/125:0,I*h/125,C*h/125,Jz*h/25};
    for(int j=0;j<8;j++)row[5+j]=proj[j];
    int m=13,R=lround(10/h);
    for(int i=R-1;i<=R+1;i++)for(int j=0;j<125;j++)row[m++]=1+x[offset+125*i+j]/(i*h);
    if(fwrite(row,sizeof(double),388,stdout)!=388)return 3;
   }
  }
  if(t==lround(T/dt))break;
  drift<<<grid,128>>>(a,v,L,.5*f*dt);
  kick<<<dim3(n-1,5),128>>>(a,v,L,h,f*dt,B,full);
  drift<<<grid,128>>>(a,v,L,.5*(f+g)*dt);
  kick<<<dim3(n-1,5),128>>>(a,v,L,h,g*dt,B,full);
  drift<<<grid,128>>>(a,v,L,.5*(f+g)*dt);
  kick<<<dim3(n-1,5),128>>>(a,v,L,h,f*dt,B,full);
  drift<<<grid,128>>>(a,v,L,.5*f*dt);
 }
}
