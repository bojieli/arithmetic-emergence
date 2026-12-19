constexpr unsigned plane=n*n;
constexpr size_t dataLen=3ull*plane*(readlen+1);
constexpr int chunks=512;
__global__ void slice(const double*a,double*record,int sign,double e){
 unsigned k=blockIdx.x*BS+threadIdx.x;if(k>=3*plane)return;
 double q=a[(100u*d-1)*plane+k]/(.0004*e);
 record[k]=sign>0?q:record[k]-q;
}
__global__ void observe(const double*field,double*out,int offset,const double*prev,double e){
 double c=sqrt(.04*(K+25*H));
 double accum[nrec]={};
 for(unsigned i=blockIdx.x*BS+threadIdx.x;i<plane;i+=BS*chunks){
  int x=i%n,y=i/n;
  int u=center(wrap(x-offset*5*d)),v=center(y);
  double X=(2*u==n?0.:.2*u/d),Y=(2*v==n?0.:.2*v/d);
  auto ptr=field+i;
  double s=2.5*d;
  double dx=(ptr[x==n-1?1-n:1]-ptr[x==0?n-1:-1])*s;
  double dy=(ptr[y==n-1?n-n*n:n]-ptr[y==0?n*n-n:-n])*s;
  double dw=(ptr[int(plane)]-ptr[-int(plane)])*s;
  double dt=(ptr[int(3*plane)]-ptr[-int(3*plane)])*s/c;
  double mean=prev[100u*d*plane+i]/e+.0002*ptr[0];
  for(int j=0;j<2;j++){
   double gain=j?1-2*gamma0*(1.0017763368134887/1.0000092692679048)*mean:1.;
   double f=-gain*dw*dt;
   int k=j*10;
   accum[k]+=f;
   accum[k+1]+=.5*(dt*dt+gain*(dw*dw-dx*dx-dy*dy));
   accum[k+2]+=gain*dw*dx;accum[k+3]+=gain*dw*dy;
   accum[k+4]-=gain*dt*dx;accum[k+5]-=gain*dt*dy;
   accum[k+6]+=f*X;accum[k+7]+=f*Y;
   accum[k+8]+=f*X*X;accum[k+9]+=f*Y*Y;
  }
 }
 __shared__ double tmp[BS];
 for(int j=0;j<nrec;j++){
  tmp[threadIdx.x]=accum[j];__syncthreads();
  for(int k=BS/2;k;k/=2){
   if(threadIdx.x<k)tmp[threadIdx.x]+=tmp[threadIdx.x+k];
   __syncthreads();
  }
  if(!threadIdx.x)out[j*chunks+blockIdx.x]=tmp[0];
  __syncthreads();
 }
}
