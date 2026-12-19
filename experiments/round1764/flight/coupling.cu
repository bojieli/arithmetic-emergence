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
__host__ __device__ double strength(int i){return 1.;}
constexpr double B=.95/4;
int product(int p,int g){
 int x=p/5%5,y=p/25,z=p%5,a=g/5%5,b=g/25,c=g%5;
 return 25*((y+b)%5)+5*((x+a)%5)+(z+c+x*b)%5;
}
__global__ void drift(double*x,const double*p,int L,double d){
 int i=blockDim.x*blockIdx.x+threadIdx.x;
 if(i>=125&&i<L-125){i+=blockIdx.y*L;x[i]+=d*p[i];}
}
__global__ void kick(const double*x,double*p,int L,double h,double d,int ell,int full,const double* coeff){
 __shared__ double t[128],z[128];
 int j=threadIdx.x,i=blockIdx.x+1,k=i*125+blockIdx.y*L;
 double lam=strength(blockIdx.y),r=h*i,u=j<125?x[k+j]:0.;
 t[j]=u;__syncthreads();
 for(int m=64;m;m/=2){if(j<m)t[j]+=t[j+m];__syncthreads();}
 double mean=t[0]/125,rho=1+mean/r,y=u-mean;
 z[j]=y*(rho+.5*lam*y/r);
 __syncthreads();
 double f=j<125?(z[nx[j]]+z[px[j]]+z[ny[j]]+z[py[j]]-4*z[j])/8:0.;
 t[j]=y*f/r;__syncthreads();
 for(int m=64;m;m/=2){if(j<m)t[j]+=t[j+m];__syncthreads();}
 if(j<125){
  double left=coeff[k+j-125],right=coeff[k+j];
  double acc=(left*(x[k+j-125]-u+u/i)+right*(x[k+j+125]-u-u/i))/(h*h);
  p[k+j]+=d*(acc+(rho+lam*y/r)*f+(1-lam)*t[0]/125);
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
 double s=atof(argv[1]),h=atof(argv[2]),dt=atof(argv[3]),W=10,A=.0512;
 int ell=atoi(argv[4]),full=atoi(argv[5]),T=4800,n=ceil((1.01*T+320)/h),L=125*(n+1);
 vector<double>x(10*L),p(10*L);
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
  double r=i*h,G=r*A*exp(-.5*r*r/(W*W)),y=2*r/s;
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
   double axis=i0[j%25];
   x[z]=r*(-U+A0*axis+A1*r1[j%25]);
   p[z]=r*(A0*f0*axis+A1*f1*i1[j%25]);
   double base=x[z]+.01*G*dis[0][j],speed=p[z]+.01*G*vel[0][j];
   double u=(r-192.)/96.,w=max(0.,1.-u*u);
   for(int c=0;c<10;c++){
    double sign=c<5?1.:-1.;
    x[z+c*L]=base+sign*.02*pow(w,6);
    p[z+c*L]=speed+sign*.02*sqrt(B)*12*u*pow(w,5)/96.;
   }
  }
 }
 vector<double> coeff(10*L);
 double speeds[]={.45,.65,.90,1.10,1.45},renorm=0.;
 for(double c:speeds)renorm+=B/(5*c*c);
 int table[125],visits[125]={},other[125]={},pos=0,ring=0;
 for(int j=0;j<125;j++)table[j]=j%5;
 mt19937_64 mixer(1762000+atoi(argv[6]));
 shuffle(table,table+125,mixer);
 for(int i=0;i<=n;i++){
  for(int j=0;j<125;j++){
   int indices[]={0,product(pos,j),(ring+j)%125,(i+j)%125,j};
   for(int b=0;b<5;b++){
    double c=speeds[table[indices[b]]];
    coeff[(b+5)*L+i*125+j]=coeff[b*L+i*125+j]=b?renorm*c*c:B;
   }
  }
  pos=product((__builtin_popcount(visits[pos]++)%2)?5:25,pos);
  ring=(ring+((__builtin_popcount(other[ring]++)%2)?1:2))%125;
 }
 if(1.45*sqrt(renorm)>1.01)return 5;
 double *deviceB;
 CK(cudaMalloc(&deviceB,coeff.size()*sizeof(double)));
 CK(cudaMemcpy(deviceB,coeff.data(),coeff.size()*sizeof(double),cudaMemcpyHostToDevice));
 double *a,*v;size_t bytes=x.size()*sizeof(double);
 CK(cudaMalloc(&a,bytes));CK(cudaMalloc(&v,bytes));CK(cudaMemcpy(a,x.data(),bytes,cudaMemcpyHostToDevice));CK(cudaMemcpy(v,p.data(),bytes,cudaMemcpyHostToDevice));
 dim3 grid((L+127)/128,10);
 int blocks=((n-1)*25+255)/256;
 double C[10],S[10],*sum;
 for(int m=0;m<2;m++)for(int z=0;z<5;z++){
  C[m*5+z]=cos(2*M_PI*(m+1)*z/5)/5;
  S[m*5+z]=-sin(2*M_PI*(m+1)*z/5)/5;
 }
 CK(cudaMemcpyToSymbol(cs,C,sizeof(C)));CK(cudaMemcpyToSymbol(sn,S,sizeof(S)));
 vector<double> partial(10*blocks);CK(cudaMalloc(&sum,partial.size()*sizeof(double)));
 double f=1/(2-cbrt(2.)),g=1-2*f;
 for(int t=0;t<=lround(T/dt);t++){
  if(t%lround(.5/dt)==0){
   charge<<<dim3(blocks,10),256>>>(a,v,sum,n,L);
   CK(cudaMemcpy(partial.data(),sum,partial.size()*sizeof(double),cudaMemcpyDeviceToHost));
   bool whole=t==0||t==lround(T/dt);
   int end=whole?n:lround(24/h)+1;
   for(int b=0;b<10;b++){
    int offset=b*L;
    size_t count=(end+1)*125*sizeof(double);
    CK(cudaMemcpy(x.data()+offset,a+offset,count,cudaMemcpyDeviceToHost));
    CK(cudaMemcpy(p.data()+offset,v+offset,count,cudaMemcpyDeviceToHost));
    double E=0,Q=0,I=0,C=0,proj[8]={};
    for(int i=1;i<end;i++){
     double r=i*h,z[125],P=0,D=0,totalB=0,K=0,J=0,U=0;
     double mean=0;
     for(int j=0;j<125;j++)mean+=x[offset+125*i+j]/125;
     for(int j=0;j<125;j++){
      int k=offset+125*i+j;
      double y=x[k]-mean;z[j]=y*(2*(1+mean/r)+strength(b)*y/r);
      double slope=(x[k+125]*i-x[k]*(i+1))/sqrt(i*(i+1.))/h;
      P+=p[k];double b0=coeff[k];totalB+=b0;D+=b0*slope;K+=.5*p[k]*p[k];J+=.5*b0*slope*slope;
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
     double H=K+U-P*P/250,G=J-.5*D*D/totalB;
     double w=clamp((24-r)/h+.5,0.,1.);
     E+=K+J+U;Q+=H+G;I+=w*H+(r<24?G:0);C+=clamp((12-r)/h+.5,0.,1.)*H+(r<12?G:0);
    }
    double Jz=0;
    for(int k=0;k<blocks;k++)Jz+=partial[b*blocks+k];
    double row[763]={whole?E*h/125:0,whole?Q*h/125:0,I*h/125,C*h/125,Jz*h/25};
    for(int j=0;j<8;j++)row[5+j]=proj[j];
    int m=13,R=lround(10/h);
    for(int i=R-1;i<=R+1;i++)for(int j=0;j<125;j++)row[m++]=1+x[offset+125*i+j]/(i*h);
    for(int radius:{512,1024,1536}){
     CK(cudaMemcpy(row+m,a+offset+125*lround(radius/h),125*sizeof(double),cudaMemcpyDeviceToHost));
     m+=125;
    }
    if(m!=763 || fwrite(row,sizeof(double),763,stdout)!=763)return 3;
   }
  }
  if(t==lround(T/dt))break;
  drift<<<grid,128>>>(a,v,L,.5*f*dt);
  kick<<<dim3(n-1,10),128>>>(a,v,L,h,f*dt,ell,full,deviceB);
  drift<<<grid,128>>>(a,v,L,.5*(f+g)*dt);
  kick<<<dim3(n-1,10),128>>>(a,v,L,h,g*dt,ell,full,deviceB);
  drift<<<grid,128>>>(a,v,L,.5*(f+g)*dt);
  kick<<<dim3(n-1,10),128>>>(a,v,L,h,f*dt,ell,full,deviceB);
  drift<<<grid,128>>>(a,v,L,.5*f*dt);
 }
}
