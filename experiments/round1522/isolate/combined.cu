#include <random>
#include <cuda_runtime.h>
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
#include "graph.h"
#include "tables.h"
using namespace std;
constexpr double B=.95;
#define CK(call) do{auto e=(call);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
__constant__ double V[45],D[45];
__global__ void drift(double*x,const double*p,int n,int w,double dt){
 int j=blockIdx.x*blockDim.x+threadIdx.x;
 if(j>=w&&j<n*w)x[j]+=p[j]*dt;
}
__global__ void synth(const double*x,double*q,int n,int m,int Q,double h){
 int a=blockIdx.x*blockDim.x+threadIdx.x,i=a/(125*Q),j=a%125,k=a/125%Q;
 if(i==0||i>=n)return;
 double y=0;
 for(int l=0;l<m;l++)y+=V[k*m+l]*x[125*(i*m+l)+j];
 q[a]=y*(2+y/(i*h));
}
__global__ void kick(const double*x,double*p,const double*q,int n,int m,int Q,double h,double dt){
 int a=blockIdx.x*blockDim.x+threadIdx.x,i=a/(125*m),j=a%125,l=a/125%m,w=125*m;
 if(i==0||i>=n)return;
 double r=i*h,F=0;
 for(int k=0;k<Q;k++){
  int u=125*(i*Q+k);double y=0;
  for(int v=0;v<m;v++)y+=V[k*m+v]*x[125*(i*m+v)+j];
  F+=D[k*m+l]*(1+y/r)*(q[u+nx[j]]+q[u+px[j]]+q[u+ny[j]]+q[u+py[j]]-4*q[u+j]);
 }
 double lap=(x[a-w]+x[a+w]-2*x[a])/(h*h)-2*l*(2*l+1)*x[a]/(r*r);
 p[a]+=dt*(B*lap+F/16);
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
 int L=atoi(argv[1]),m=L/2+1,Q=L+1,w=m*125,mode=atoi(argv[5]);
 double h=atof(argv[2]),dt=atof(argv[3]),e=atof(argv[4]),A=.0512,W=20;
 int n=ceil((sqrt(B)*4800+108)/h),size=(n+1)*w;
 const double *v=L==4?V4:L==6?V6:V8,*d=L==4?D4:L==6?D6:D8,*weights=L==4?W4:L==6?W6:W8;
 CK(cudaMemcpyToSymbol(V,v,m*Q*sizeof(double)));CK(cudaMemcpyToSymbol(D,d,m*Q*sizeof(double)));
 vector<double>x(size),p(size);
 mt19937_64 rng(atoi(argv[6]));normal_distribution<double> normal;
 double dis[125],vel[125];
 for(int j=0;j<125;j++){dis[j]=normal(rng);vel[j]=.4*normal(rng);}
 for(int j=0;j<25;j++){
  double a=0,b=0;
  for(int y=0;y<5;y++){a+=dis[25*y+j];b+=vel[25*y+j];}
  for(int y=0;y<5;y++){dis[25*y+j]-=a/5;vel[25*y+j]-=b/5;}
 }
 double s=1.25;int full=atoi(argv[7]);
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
  double g=e*r*r/(sqrt(5.)*W*W);
  double norm=sqrt(1+g*g);
  if(mode==2 || mode==3 || mode==5){A0/=norm;A1/=norm;}
  if(mode==3)g=0.;
  if(mode==5)g*=norm;
  for(int j=0;j<125;j++){
   int t=i*w+j;
   auto &c=modes[3];
   x[t]=r*(-U+A0*c[0][j]+A1*c[2][j])+.006*G*dis[j];
   p[t]=r*(A0*f0*c[1][j]+A1*f1*c[3][j])+.006*G*vel[j];
   double b=mode==1?-A1:A1;
   x[t+125]=r*g*(A0*c[0][j]+b*c[2][j]);
   p[t+125]=r*g*(A0*f0*c[1][j]+b*f1*c[3][j]);
  }
 }
 double *u,*z,*q;size_t bytes=size*sizeof(double);
 CK(cudaMalloc(&u,bytes));CK(cudaMalloc(&z,bytes));CK(cudaMalloc(&q,(n+1)*125*Q*sizeof(double)));
 CK(cudaMemcpy(u,x.data(),bytes,cudaMemcpyHostToDevice));CK(cudaMemcpy(z,p.data(),bytes,cudaMemcpyHostToDevice));
 int grid=(size+127)/128,gq=((n+1)*125*Q+127)/128;
 int blocks=((n-1)*m*25+255)/256;
 double C[10],S[10],*sum;
 for(int m=0;m<2;m++)for(int z=0;z<5;z++){
  C[m*5+z]=cos(2*M_PI*(m+1)*z/5)/5;
  S[m*5+z]=-sin(2*M_PI*(m+1)*z/5)/5;
 }
 CK(cudaMemcpyToSymbol(cs,C,sizeof(C)));CK(cudaMemcpyToSymbol(sn,S,sizeof(S)));
 vector<double> partial(blocks);CK(cudaMalloc(&sum,partial.size()*sizeof(double)));
 double k=1/(2-cbrt(2.)),l=1-2*k;
 for(int t=0;t<=lround(4800/dt);t++){
  if(t%lround(.5/dt)==0){
   double row[37]={};bool all=t%lround(12/dt)==0;
   int end=all?n:lround(24/h)+1;
   charge<<<blocks,256>>>(u+w-125,z+w-125,sum,(n-1)*m+1,0);
   CK(cudaMemcpy(partial.data(),sum,partial.size()*sizeof(double),cudaMemcpyDeviceToHost));
   for(double val:partial)row[4]+=h*val/25;
   size_t count=(end+1)*w*sizeof(double);
   CK(cudaMemcpy(x.data(),u,count,cudaMemcpyDeviceToHost));
   CK(cudaMemcpy(p.data(),z,count,cudaMemcpyDeviceToHost));
   for(int loc=0;loc<4;loc++){
    int i=loc?lround(10/h):1;
    for(int a=0;a<m;a++){
     double factor=(loc==0||loc==3?(a==0?1.:0.):loc==1?sqrt(4*a+1.):v[a])/(125*i*h);
     for(int j=0;j<125;j++)for(int b=0;b<4;b++){
      int ix=i*w+125*a+j;
      row[5+8*loc+b]+=factor*x[ix]*modes[3][b][j];
      row[9+8*loc+b]+=factor*p[ix]*modes[3][b][j];
     }
    }
   }
   {
    for(int i=1;i<end;i++){
     double r=i*h,K=0,H=0,J=0,I=0,U=0;
     for(int a=0;a<m;a++){
      double P=0,G=0,X=0,kin=0,grad=0,ang=2*a*(2*a+1)/(r*r);
      for(int j=0;j<125;j++){
       int b=i*w+a*125+j;double slope=(x[b+w]*i-x[b]*(i+1))/sqrt(i*(i+1.))/h;
       P+=p[b];X+=x[b];G+=slope;kin+=.5*(p[b]*p[b]+B*ang*x[b]*x[b]);grad+=.5*B*slope*slope;
      }
      K+=kin;H+=kin-(P*P+B*ang*X*X)/250;J+=grad;I+=grad-B*G*G/250;
     }
     for(int b=0;b<Q;b++){
      double y[125]={};
      for(int j=0;j<125;j++){
       for(int a=0;a<m;a++)y[j]+=v[b*m+a]*x[i*w+a*125+j];
       y[j]*=2+y[j]/r;
      }
      for(int j=0;j<125;j++){
       int X=j/5%5,Z=j%5,Y=j/25;
       double dx=y[25*Y+5*((X+1)%5)+Z]-y[j],dy=y[25*((Y+1)%5)+5*X+(Z+X)%5]-y[j];
       U+=weights[b]*(dx*dx+dy*dy)/64;
      }
     }
     double f=clamp((24-r)/h+.5,0.,1.);
     if(all){row[0]+=K+J+U;row[1]+=H+I+U;}row[2]+=f*(H+U)+(r<24?I:0);row[3]+=f*(K+U)+(r<24?J:0);
    }
    for(int j=0;j<4;j++)row[j]*=h/125;
   }
   if(fwrite(row,sizeof(double),37,stdout)!=37)return 2;
  }
  if(t==lround(4800/dt))break;
  drift<<<grid,128>>>(u,z,n,w,k*.5*dt);
  for(int a=0;a<3;a++){
   synth<<<gq,128>>>(u,q,n,m,Q,h);
   kick<<<grid,128>>>(u,z,q,n,m,Q,h,dt*(a==1?l:k));
   drift<<<grid,128>>>(u,z,n,w,(a==2?k:k+l)*.5*dt);
  }
 }
 CK(cudaDeviceSynchronize());
}
