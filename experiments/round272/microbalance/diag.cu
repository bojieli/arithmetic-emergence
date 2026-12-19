constexpr int planes=n*n,blocks=384;
constexpr double h=.2/d,C0=K+25*H,c2=.04*C0;
__device__ double checker(int t){
 return (t&3)==1||(t&3)==2?1+.04*(-.8+.2*log(84.79318771573914)):1.;
}
__device__ double read(const double*a,const double*b,unsigned i){return (a[i]-b[i])/.0004;}
__device__ double derivative(const double*a,const double*b,unsigned i,int x){
 return (read(a,b,i+(x==n-1?1-n:1))-read(a,b,i+(x==0?n-1:-1)))/(.4/d);
}
__device__ double mask(int w){return w< -40*d||w>100*d?0.:(w== -40*d||w==100*d?.5:1.);}
__device__ double prefactor(){
 double e=checker(1);
 return 1./(h*C0*.5*(1+e*e));
}
template<int size> __device__ void store(double*out,double (&s)[size]){
 __shared__ double tmp[BS];
 for(int k=0;k<size;k++){
  tmp[threadIdx.x]=s[k];__syncthreads();
  for(int j=BS/2;j;j/=2){
   if(threadIdx.x<j)tmp[threadIdx.x]+=tmp[threadIdx.x+j];
   __syncthreads();
  }
  if(threadIdx.x==0)out[k*blocks+blockIdx.x]+=tmp[0];
  __syncthreads();
 }
}
__device__ double filt(const double*z,int k,int x,int y,int w){
 return z[k]-lap(z,k,x,y,w)/C;
}
__global__ void force(const double*a,const double*b,const double*src,const double*direct,const double*stab,double*out,int start,int sign){
 double s[3]={};
 for(int k=blockIdx.x*BS+threadIdx.x;k<N;k+=blocks*BS){
  int w=center(start+k/A);
  if(!mask(w))continue;
  int x=k%n,y=k/n%n,r=k/A+5,id=k+5*A;
  double f=-prefactor()*sign*mask(w)*derivative(a,b,k+A*start,x)/.0004;
  s[0]+=f*filt(src,id,x,y,r);
  s[1]+=f*filt(direct,id,x,y,r);
  s[2]+=f*filt(stab,id,x,y,r);
 }
 store(out,s);
}
__global__ void moment(const double*a,const double*b,const double*p,const double*r,double*out,int start){
 double s[5]={};
 for(int k=blockIdx.x*BS+threadIdx.x;k<N;k+=blocks*BS){
  unsigned i=k+1u*start*A;
  int z=i/A,w=center(z),x=k%n;
  double m=mask(w);
  if(!m)continue;
  double U=read(a,b,i),X=derivative(a,b,i,x);
  s[0]-=X*m*(read(p,r,i)-U)*prefactor()*h/.04;
  for(int q=0;q<2;q++){
   int step=q?5:1;
   double coeff=X*prefactor()*(q?H:K);
   if(w+step>=100*d)s[1+q]+=coeff*(m-mask(w+step))*(read(a,b,i+step*A)-U);
   if(w-step<=-40*d)s[3+q]-=coeff*(m-mask(w-step))*(read(a,b,i-step*A)-U);
  }
 }
 store(out+3*blocks,s);
}
__global__ void cache(const double*p,const double*r,double*old){
 unsigned k=blockIdx.x*BS+threadIdx.x;if(k<planes)old[k]=read(p,r,100*d*A+k);
}
__global__ void probe(const double*a,const double*b,const double*p,const double*r,const double*old,double*out,int t){
 double s[4]={};
 for(int k=blockIdx.x*BS+threadIdx.x;k<planes;k+=blocks*BS){
  unsigned i=k+100*d*A;
  int x=k%n,y=k/n;
  double dx=derivative(a,b,i,x)/checker(t);
  double dy=(read(a,b,i+(y==n-1?n-planes:n))-read(a,b,i+(y==0?planes-n:-n)))/(.4/d*checker(t));
  double dw=(read(a,b,i+A)-read(a,b,i-A))/(.4/d*checker(t));
  double dt=(read(p,r,i)/checker(t+1)-old[k]/checker(t-1))/(.4/d*sqrt(c2));
  int off=center(wrap(x-80*d));
  s[0]+=dx*dw;s[1]+=.5*(dt*dt+dw*dw-dx*dx-dy*dy);
  s[2]-=dt*dw;s[3]-=dt*dw*(2*off==n?0.:off*h);
 }
 store(out+8*blocks,s);
}
