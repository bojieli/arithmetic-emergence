__global__ void edgeFirst(const double*q,double*lap,double*b,double*delta){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double sum=0,l=0;
 for(unsigned z=0;z<5;z++){
  unsigned i=k+z*V;
  sum+=q[i];lap[i]=L<true>(q,x,y,w,z);l+=lap[i];
 }
 delta[k]=.2*l/C;
 double s=.2*sum-delta[k];
 b[k]=s/sqrt(1+s*s);
}
__device__ void contribution(const double*q,const double*b,const double*delta,double bi,double vi,int j,unsigned z,
                             double weight,double& t,double& m){
 double diff=vi-(q[j+z*V]-delta[j]);
 t+=weight*(bi+b[j])*diff;
 m+=.5*weight*diff*diff;
}
__global__ void edgeSecond(const double*q,const double*b,const double*delta,double*prod,double*src){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double bi=b[k],db=(1-bi*bi)*sqrt(1-bi*bi),sum=0;
 #pragma unroll 1
 for(int z=0;z<5;z++){
  unsigned i=k+unsigned(z)*V;
  double vi=q[i]-delta[k],t=0,m=0;
  #pragma unroll
  for(int h=0;h<4;h++){
   int r=h==0?1:h==1?-1:h==2?5:-5;
   double weight=h<2?K:1.;
   contribution(q,b,delta,bi,vi,alongX(x+r,y,w),z,weight,t,m);
   contribution(q,b,delta,bi,vi,k+M*(wrap(y+r)-y),(z+50+r*(x%5))%5,weight,t,m);
   contribution(q,b,delta,bi,vi,k+M*n*(wrap(w+r)-w),z,weight,t,m);
  }
  prod[i]=t;sum+=t+db*m;
 }
 src[k]=.2*sum;
}
__global__ void localSum(const double*src,double*part){
 int k=blockIdx.x*BS+threadIdx.x;
 int x=k%M;
 double v=warpSum(k<V?src[k]*(x&&x<H?2.:1.):0.);
 __shared__ double a[BS/32];
 int lane=threadIdx.x%32,warp=threadIdx.x/32;
 if(!lane)a[warp]=v;
 __syncthreads();
 if(!warp){v=warpSum(lane<BS/32?a[lane]:0.);if(!lane)part[blockIdx.x]=v;}
}
__global__ void totalSum(const double*part,double*out){
 double v=0;
 for(int i=threadIdx.x;i<NB;i+=BS)v+=part[i];
 v=warpSum(v);
 __shared__ double a[BS/32];
 int lane=threadIdx.x%32,warp=threadIdx.x/32;
 if(!lane)a[warp]=v;
 __syncthreads();
 if(!warp){v=warpSum(lane<BS/32?a[lane]:0.);if(!lane)*out=v;}
}
