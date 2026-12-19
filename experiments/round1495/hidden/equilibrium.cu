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
 int ell=atoi(argv[4]),full=atoi(argv[5]),T=30000,n=ceil((sqrt(B)*T+86*s)/h),L=125*(n+1);
 vector<double>x(5*L),p(5*L);
 mt19937_64 rng(atoi(argv[6]));normal_distribution<double> normal;
 double dis[4][125],vel[4][125];
 for(int c=0;c<4;c++)for(int j=0;j<125;j++){dis[c][j]=normal(rng);vel[c][j]=.4*normal(rng);}
 for(int c=0;c<4;c++)for(int j=0;j<25;j++){
  double a=0,b=0;
  for(int y=0;y<5;y++){a+=dis[c][25*y+j];b+=vel[c][25*y+j];}
  for(int y=0;y<5;y++){dis[c][25*y+j]-=a/5;vel[c][25*y+j]-=b/5;}
 }
 double basis[7][125]={};
 FILE *inp=fopen("basis.txt","r");
 if(!inp)return 11;
 for(int k=0;k<4;k++)for(double &v:basis[k])if(fscanf(inp,"%lf",&v)!=1)return 12;
 fclose(inp);
 for(int j=0;j<125;j++)basis[4][j]=dis[0][j];
 for(int m=1;m<=2;m++)for(int block=0;block<125;block+=5){
  for(int z=0;z<5;z++)for(int t=0;t<5;t++)
   basis[4+m][block+z]+=dis[0][block+t]*sin(2*M_PI*m*(t-z)/5);
 }
 for(int k=4;k<7;k++){
  for(int rep=0;rep<2;rep++)for(int i=0;i<k;i++){
   double dot=0;
   for(int j=0;j<125;j++)dot+=basis[i][j]*basis[k][j];
   for(int j=0;j<125;j++)basis[k][j]-=dot*basis[i][j];
  }
  double norm=0;
  for(double v:basis[k])norm+=v*v;
  if(norm<1e-14)return 13;
  for(double &v:basis[k])v/=sqrt(norm);
 }
 for(int j=0;j<125;j++)vel[2][j]=-vel[0][j];
 for(auto &row:basis){
  double c=0;
  for(int j=0;j<125;j++)c+=row[j]*vel[0][j];
  for(int j=0;j<125;j++)vel[2][j]+=2*c*row[j];
 }
 for(auto &row:basis){
  double err=0;
  for(int j=0;j<125;j++)err+=(vel[2][j]-vel[0][j])*row[j];
  if(abs(err)>1e-11)return 16;
 }
 double original=0,changed=0,distance=0;
 for(int j=0;j<125;j++){
  original+=vel[0][j]*vel[0][j];changed+=vel[2][j]*vel[2][j];
  distance+=pow(vel[0][j]-vel[2][j],2);
 }
 if(abs(changed-original)>1e-11*original||distance<=original)return 14;
 for(int j=0;j<25;j++){
  double avg=0;
  for(int y=0;y<5;y++)avg+=vel[2][25*y+j];
  if(abs(avg)>1e-10)return 15;
 }
 fprintf(stderr,"velocity distance fraction %.17g\n",sqrt(distance/original));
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
   for(int c=0;c<4;c++){
    double eps=c%2?-.006:.006;
    x[z+(c+1)*L]=x[z]+eps*G*dis[0][j];
    p[z+(c+1)*L]=p[z]+eps*G*vel[c<2?0:2][j];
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
   bool whole=t==0||t==lround(15000/dt)||t==lround(7500/dt)||t==lround(4800/dt)||t==lround(T/dt);
   int end=whole?n:lround(24*s/h)+1;
   for(int b=0;b<5;b++){
    int offset=b*L;
    size_t count=(end+1)*125*sizeof(double);
    CK(cudaMemcpy(x.data()+offset,a+offset,count,cudaMemcpyDeviceToHost));
    CK(cudaMemcpy(p.data()+offset,v+offset,count,cudaMemcpyDeviceToHost));
    double E=0,Q=0,Sinside=0,I=0,C=0,proj[8]={};
    for(int i=1;i<end;i++){
     double r=i*h,z[125],P=0,D=0,K=0,J=0,U=0;
     for(int j=0;j<125;j++){
      int k=offset+125*i+j;
      z[j]=x[k]*(2+x[k]/r);
      double slope=(x[k+125]*i-x[k]*(i+1))/sqrt(i*(i+1.))/h;
      P+=p[k];D+=slope;K+=.5*p[k]*p[k];J+=.5*B*slope*slope;
      if(i==1){
       double w[]={modes[ell][0][j],modes[ell][1][j],modes[ell][2][j],modes[ell][3][j]};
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
     Sinside+=clamp((24*s-r)/h+.5,0.,1.)*H+(r<24*s?G:0);
     E+=K+J+U;Q+=H+G;I+=w*H+(r<24?G:0);C+=w*(K+U)+(r<24?J:0);
    }
    double Jz=0;
    for(int k=0;k<blocks;k++)Jz+=partial[b*blocks+k];
    double row[389]={whole?E*h/125:0,whole?Q*h/125:0,I*h/125,C*h/125,Jz*h/25};
    for(int j=0;j<4;j++)row[5+j]=proj[j];
    int m=9,R=lround(10/h);
    for(int i=R-1;i<=R+1;i++)for(int j=0;j<125;j++)row[m++]=1+x[offset+125*i+j]/(i*h);
    for(int j=0;j<4;j++)row[384+j]=proj[4+j];
    row[388]=Sinside*h/125;
    if(fwrite(row,sizeof(double),389,stdout)!=389)return 3;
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
