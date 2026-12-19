__global__ void project(const double*m,double*s,int d){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=medium::wrap(cent(k/M%n)),w=medium::wrap(d+cent(k/M/n));
 int j=x+medium::M*(y+medium::n*w);
 double ell=0.;
 #pragma unroll
 for(int h=0;h<4;h++){
  #pragma unroll
  for(int ax=0;ax<3;ax++)ell+=freeweight(h)*(m[j]-m[medium::neighbor(x,y,w,ax,jump(h))]);
 }
 s[k]=m[j]-ell/C;
}
