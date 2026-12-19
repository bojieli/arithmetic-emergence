#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cuda_runtime.h>
#define ck(x) do{auto e=(x);if(e){fprintf(stderr,"%s %d\n",cudaGetErrorString(e),__LINE__);exit(2);}}while(0)
__global__ void step(const double* __restrict__ x,double* __restrict__ v, double* __restrict__ out,int R,int Z,double h,double dt,double kt,double impulse,double ctr,const double *hist,int it,double Q){
 int idx=blockIdx.x*blockDim.x+threadIdx.x;
 int i=idx/Z,j=idx%Z;
 if(i>=R)return;

 int S=R*Z;
 double z=(j-Z/2)*h;
 double r=hypot(z,i*h);
 double damp=exp(-dt*.25*pow(fmax(0.,(r-(h*(R-1)-200))/200),3));
 double force=impulse*(z-ctr)*pow(cos(fmin(1.,fmax(0.,(r-90.)/30.))*1.5707963267948966),2.);
 double corr=0.,next=0.;
 if(r>h*(R-1)-200){
    int index=it-int(round(r/dt));
    if(index>=0){
      const double *at=hist+3*index;
      double C=Q/r,mu=z/r;
      next=C*(at[3]-mu*(at[4]/r+at[5]));
      corr=(1-damp)*(next-C*(at[0]-mu*(at[1]/r+at[2])))/dt;
    }
 }
 if(i>=R-2||j<2||j>=Z-2){for(int k=0;k<25;k++){int pos=k*R*Z+idx;out[pos]=-Q/r+next;}return;}
 #pragma unroll
 for(int u=0;u<5;u++){
  double b[5],sum=0;
  #pragma unroll
  for(int k=0;k<5;k++){double t=x[(5*u+k)*S+idx];b[k]=t*(2+t);sum+=t;}
  #pragma unroll
  for(int k=0;k<5;k++){
   int n=(5*u+k)*S+idx;
   double t=x[((5*u+k+5)%25)*S+idx],q=x[((5*u+k+20)%25)*S+idx];
   const double*a=x+n;
   double grad=(1+*a)*(4*b[k]-b[(k+u)%5]-b[(k+5-u)%5]-t*(2+t)-q*(2+q))/16;
   double zz=16*(a[1]+a[-1])-30*(*a)-a[2]-a[-2];
   double rr=i==0?2*(32*a[Z]-30*(*a)-2*a[2*Z]):
       16*(a[Z]+a[-Z])-30*(*a)-a[2*Z]-a[i==1?0:-2*Z]+(8*(a[Z]-a[-Z])-a[2*Z]+a[i==1?0:-2*Z])/i;
   double vel=v[n]+kt*((zz+rr)/(12*h*h)-grad)+force*(*a-.2*sum);
   v[n]=damp*vel+corr;out[n]=*a+dt*v[n];
  }
 }
}
__global__ void moment(const double*x,const double*v,double h,int R,int Z,double*stats){
 int idx=blockIdx.x*blockDim.x+threadIdx.x;
 int i=idx/Z,j=idx%Z;
 if(i>=R)i=R;
 int S=R*Z;
 double q1=0,q2=0,rr=0,z=(j-Z/2)*h;
 const double s1[5]={0.,.9510565162951535,.5877852522924731,-.5877852522924731,-.9510565162951535};
 const double s2[5]={0.,.5877852522924731,-.9510565162951535,.9510565162951535,-.5877852522924731};
 if(i*h<150&&fabs(z)<150){
 #pragma unroll
 for(int u=0;u<5;u++){
   #pragma unroll
   for(int k=0;k<5;k++){
    double a=0,b=0;
    #pragma unroll
    for(int l=0;l<5;l++){
       double val=x[(5*u+l)*S+idx];a+=s1[(k+5-l)%5]*val;b+=s2[(k+5-l)%5]*val;
    }
    q1+=a*.2*v[(5*u+k)*S+idx];q2+=b*.4*v[(5*u+k)*S+idx];rr+=b*b*.16;
   }
 }
 }
 double I=(q2-4*q1)*(i?i:1./12.);
 double vals[6]={I,I*z,I*z*z,I*(i*h)*(i*h),q2*(i?i:1./12.),q1*(i?i:1./12.)};
 for(int k=0;k<6;k++){
    double t=vals[k];
    for(int a=16;a>0;a/=2)t+=__shfl_down_sync(0xffffffff,t,a);
    if(!(threadIdx.x%32))atomicAdd(stats+k,t);
 }
}

__global__ void energy(const double*x,const double*v,double h,int R,int Z,double*stats,double kt,double imp,double ctr){
 int idx=blockIdx.x*blockDim.x+threadIdx.x;
 int i=idx/Z,j=idx%Z;
 int S=R*Z;
 double z=(j-Z/2)*h,r=hypot(z,i*h),e=0.;
 if(r<150){
 double force=imp*(z-ctr)*pow(cos(fmin(1.,fmax(0.,(r-90.)/30.))*1.5707963267948966),2.);
 #pragma unroll
 for(int u=0;u<5;u++){
  double b[5],sum=0;
  #pragma unroll
  for(int k=0;k<5;k++){double t=x[(5*u+k)*S+idx];b[k]=t*(2+t);sum+=t;}
  #pragma unroll
  for(int k=0;k<5;k++){
   int n=(5*u+k)*S+idx;
   double t=x[((5*u+k+5)%25)*S+idx],q=x[((5*u+k+20)%25)*S+idx];
   const double*a=x+n;
   double dg=(4*b[k]-b[(k+u)%5]-b[(k+5-u)%5]-t*(2+t)-q*(2+q))/16;
   double zz=16*(a[1]+a[-1])-30*(*a)-a[2]-a[-2];
   double rr=i==0?2*(32*a[Z]-30*(*a)-2*a[2*Z]):
       16*(a[Z]+a[-Z])-30*(*a)-a[2*Z]-a[i==1?0:-2*Z]+(8*(a[Z]-a[-Z])-a[2*Z]+a[i==1?0:-2*Z])/i;
   double vel=v[n]+kt*((zz+rr)/(12*h*h)-(1+*a)*dg+force*(*a-.2*sum));
   double gz=(8*(a[1]-a[-1])-a[2]+a[-2])/(12*h);
   double gr=i==0?0:(8*(a[Z]-a[-Z])-a[2*Z]+a[i==1?0:-2*Z])/(12*h);
   e+=.5*(vel*vel+gz*gz+gr*gr)+.25*b[k]*dg;
  }
 }
 }
 e*=i?i:1./12.;
 double vals[4]={e,e*z,r<100?e:0.,r<100?e*z:0.};
 for(int k=0;k<4;k++){
    double t=vals[k];
    for(int a=16;a>0;a/=2)t+=__shfl_down_sync(0xffffffff,t,a);
    if(!(threadIdx.x%32))atomicAdd(stats+k,t);
 }
}

int main(int argc,char**argv){
 double h=atof(argv[1]),dt=atof(argv[2]),D=atof(argv[5]),lam=atof(argv[6]),T=atof(argv[7]);
 int R=atoi(argv[3]),Z=atoi(argv[4]);size_t size=25L*R*Z*8;
 double *x,*v,*out,*ax,*p=(double*)malloc(size);
 ck(cudaMalloc(&x,size));ck(cudaMalloc(&v,size));ck(cudaMalloc(&out,size));
 if(fread(p,1,size,stdin)!=size)return 3;
 ck(cudaMemcpy(x,p,size,cudaMemcpyHostToDevice));ck(cudaMemcpy(out,p,size,cudaMemcpyHostToDevice));
 if(fread(p,1,size,stdin)!=size)return 3;ck(cudaMemcpy(v,p,size,cudaMemcpyHostToDevice));
 int stride=lround(.5/dt),N=lround(T/dt),logs=N/stride+1;
 ck(cudaMalloc(&ax,logs*25L*Z*8));
 double *stats;ck(cudaMalloc(&stats,logs*10*8));ck(cudaMemset(stats,0,logs*10*8));
 double *measure;ck(cudaMalloc(&measure,6*8));int local=atoi(argv[8]);double spacing=atof(argv[9]);
 double *hist;ck(cudaMalloc(&hist,(N+2)*3*8));
 double Q;
 if(fread(&Q,8,1,stdin)!=1||fread(p,8,(N+2)*3,stdin)!=(N+2)*3)return 7;
 ck(cudaMemcpy(hist,p,8*(N+2)*3,cudaMemcpyHostToDevice));
 for(int i=0;i<=N;i++){
    if(i%stride==0)moment<<<(R*Z+127)/128,128>>>(x,v,h,R,Z,stats+10*(i/stride));
    if(i%stride==0)ck(cudaMemcpy2DAsync(ax+i/stride*25L*Z,Z*8,x,Z*R*8,Z*8,25,cudaMemcpyDeviceToDevice));

    double F=0.,G=0.;
    for(int a=11;a<argc;a++){
      double u=i*dt-atof(argv[a]);
      if(u<0||u>2*spacing+D)continue;
      for(int j=0;j<3;j++){
         double t=u-j*spacing,b=2*M_PI/D,c=j==1?-2:1;
         if(t>0&&t<D)F+=c*2*pow(sin(M_PI*t/D),2.)/D;
         if(t>0)G+=c*(t>=D?t-D/2:(.5*t*t+(cos(b*t)-1)/(b*b))/D);
      }
    }
    double imp=lam*dt*F/fmax(1.,argc-11.),ctr=atof(argv[10])*G/fmax(1.,argc-11.);
    if(i%stride==0)energy<<<(R*Z+127)/128,128>>>(x,v,h,R,Z,stats+10*(i/stride)+6,i?dt/2:0,i?imp/dt:0,ctr);
    if(i==N)break;
    step<<<(R*Z+127)/128,128>>>(x,v,out,R,Z,h,dt,i?dt:dt/2,imp,ctr,hist,i,Q);
    double*t=x;x=out;out=t;
 }
 ck(cudaGetLastError());
 double*b=(double*)malloc(logs*25L*Z*8);ck(cudaMemcpy(b,ax,logs*25L*Z*8,cudaMemcpyDeviceToHost));fwrite(b,8,logs*25L*Z,stdout);ck(cudaMemcpy(b,stats,logs*10*8,cudaMemcpyDeviceToHost));fwrite(b,8,logs*10,stdout);
}
