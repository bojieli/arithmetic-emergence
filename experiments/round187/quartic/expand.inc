__device__ double dotp(Z a,Z b){return a.x*b.x+a.y*b.y;}
__device__ double L0(const double*v,int k,int x,int y,int w){
 double a=0;
 #pragma unroll
 for(int h=0;h<4;h++){
  #pragma unroll
  for(int ax=0;ax<3;ax++){
   int j=neighbor(x,y,w,ax,jump(h));
   a+=freeweight(h)*(v[k]-v[j]);
  }
 }
 return a;
}
__global__ void filter(const double*m,const double*M3,double*s,double*t){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double a=m[k]-L0(m,k,x,y,w)/C;
 s[k]=a;t[k]=M3[k]-L0(M3,k,x,y,w)/C-.5*a*a*a;
}
template<bool dual>
__global__ void evolve(const Z*q,Z*prev,const Z*r,Z*prior,const Z*p,Z*old,const Z*u,Z*last,const Z*v,Z*before,
      const double*s,const double*t,double*b0,double*b2,double fp){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 Z Fq={},Fr={},Fp={},Fu={},Fv={};
 double m=0.,m2=0.;
 #pragma unroll 1
 for(int h=0;h<(BLEND?6:4);h++){
  int step=jump(h);
  #pragma unroll
  for(int ax=0;ax<3;ax++){
   int j=neighbor(x,y,w,ax,step);
   double a=freeweight(h),b=interaction(h),z=s[k]+s[j],d=s[k]-s[j];
   Z dq=q[k]-rotate(q[j],ax,x,step,1),dr=r[k]-rotate(r[j],ax,x,step,1);
   Fq=Fq-a*dq;Fr=Fr-a*dr+(b*z)*dq;
   m+=.25*b*mag(dq);
   m2+=b*(z*d+.5*d*d+.5*dotp(dq,dr));
   if(dual){
    Z dp=p[k]-rotate(p[j],ax,x,step,2),du=u[k]-rotate(u[j],ax,x,step,2),dv=v[k]-rotate(v[j],ax,x,step,2);
    Fp=Fp-a*dp;Fu=Fu-a*du+(b*z)*dp;
    Fv=Fv-a*dv+(b*z)*du+(b*(t[k]+t[j]))*dp;
    m+=.25*b*mag(dp);m2+=.5*b*dotp(dp,du);
   }
  }
 }
 prev[k]=2.*q[k]-prev[k]+.04*(fp*q[k]+Fq);
 prior[k]=2.*r[k]-prior[k]+.04*(fp*r[k]+Fr);
 if(dual){
  old[k]=2.*p[k]-old[k]+.04*(fp*p[k]+Fp);
  last[k]=2.*u[k]-last[k]+.04*(fp*u[k]+Fu);
  before[k]=2.*v[k]-before[k]+.04*(fp*v[k]+Fv);
 }
 b0[k]=m;b2[k]=m2-1.5*s[k]*s[k]*m;
}
__global__ void meanstep(const double*m,double*prev,const double*b,double fp){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 prev[k]=2.*m[k]-prev[k]+.04*(fp*m[k]-L0(m,k,x,y,w)+b[k]-L0(b,k,x,y,w)/C);
}
