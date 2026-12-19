__global__ void energy(const double*x,const double*v,double h,int R,int Z,double*stats,double kt,double imp){
 int idx=blockIdx.x*blockDim.x+threadIdx.x;
 int i=idx/Z,j=idx%Z;
 int S=R*Z;
 double z=(j-Z/2)*h,r=hypot(z,i*h),e=0.;
 if(r<150){
 double force=imp*z*pow(cos(fmin(1.,fmax(0.,(r-90.)/30.))*1.5707963267948966),2.);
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
