__device__ Z cj(Z z){return {z.x,-z.y};}
__device__ Z prod(Z a,Z b){return {a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x};}
__global__ void interference(const Z*q,const Z*p,Z*b){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 Z a=q[k],c=p[k],out={};
 #pragma unroll
 for(int h=0;h<(BLEND?6:4);h++){
  int r=jump(h);
  #pragma unroll
  for(int ax=0;ax<3;ax++){
   int j=neighbor(x,y,w,ax,r);
   Z dq=a-rotate(q[j],ax,x,r,1);
   Z dp=c-rotate(p[j],ax,x,r,1);
   out=out+interaction(h)*prod(dp,cj(dq));
  }
 }
 b[k]=.25*out;
}
__global__ void crossmean(const Z*m,Z*prior,const Z*b,Z*s,double fp){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 Z l={},lb={};
 #pragma unroll
 for(int h=0;h<4;h++){
  #pragma unroll
  for(int ax=0;ax<3;ax++){
   int j=neighbor(x,y,w,ax,jump(h));
   l=l+freeweight(h)*(m[k]-m[j]);
   lb=lb+freeweight(h)*(b[k]-b[j]);
  }
 }
 prior[k]=2.*m[k]-prior[k]+.04*(fp*m[k]-l+b[k]-(1./C)*lb);
 s[k]=m[k]-(1./C)*l;
}
__global__ void receive(const Z*q,const Z*p,Z*prev,const Z*r,Z*old,const Z*u,Z*prior,const Z*v,Z*before,const double*s,const Z*c,double fp){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 Z lp={},lr={},lu={},lv={},copy={},exc={},neg={};
 #pragma unroll 1
 for(int h=0;h<(BLEND?6:4);h++){
  int step=jump(h);
  #pragma unroll
  for(int ax=0;ax<3;ax++){
   int j=neighbor(x,y,w,ax,step);
   Z dp=p[k]-rotate(p[j],ax,x,step,1),dq=q[k]-rotate(q[j],ax,x,step,1);
   double a=freeweight(h),b=interaction(h);
   lp=lp+a*dp;
   lr=lr+a*(r[k]-rotate(r[j],ax,x,step,1));
   lu=lu+a*(u[k]-rotate(u[j],ax,x,step,1));
   lv=lv+a*(v[k]-rotate(v[j],ax,x,step,1));
   copy=copy+(b*(s[k]+s[j]))*dp;
   exc=exc+b*prod(c[k]+c[j],dq);
   neg=neg+b*prod(cj(c[k]+c[j]),dq);
  }
 }
 prev[k]=2.*p[k]-prev[k]+.04*(fp*p[k]-lp);
 old[k]=2.*r[k]-old[k]+.04*(fp*r[k]-lr+copy);
 prior[k]=2.*u[k]-prior[k]+.04*(fp*u[k]-lu+exc);
 before[k]=2.*v[k]-before[k]+.04*(fp*v[k]-lv+neg);
}
