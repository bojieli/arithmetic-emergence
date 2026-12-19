__global__ void measure(const Z*p,const Z*old,const Z*u,const Z*last,const Z*v,const Z*before,const double*s,const double*t,double*partial,int center){
 int k=blockIdx.x*BS+threadIdx.x;
 double d[NC]={};
 if(k<V){
  int x=k%M,y=k/M%n,w=k/M/n;
  int pos=cent(wrap(w-center));
  d[0]=cross(p[k],old[k])/.2;
  d[1]=(cross(u[k],old[k])+cross(p[k],last[k]))/.2;
  d[2]=(cross(v[k],old[k])+cross(p[k],before[k])+cross(u[k],last[k]))/.2;
  for(int c=0;c<3;c++)d[c+3]=d[c]*.2*pos;
  #pragma unroll
  for(int h=0;h<(BLEND?6:4);h++){
   int r=jump(h),j=neighbor(x,y,w,2,r);
   double a=.1*(cent(wrap(wrap(w+r)-center))-pos),l=freeweight(h),b=interaction(h),z=s[k]+s[j];
   double i0=cross(p[k],p[j]),i2=cross(u[k],p[j])+cross(p[k],u[j]),i4=cross(v[k],p[j])+cross(p[k],v[j])+cross(u[k],u[j]);
   d[6]+=a*l*i0;
   d[7]+=a*(l*i2-b*z*i0);
   d[8]+=a*(l*i4-b*z*i2-b*(t[k]+t[j])*i0);
  }
  int a=neighbor(x,y,w,2,5),b=neighbor(x,y,w,2,-5);
  d[9]=.5*d[0]*(s[a]-s[b]);
  d[10]=.5*(d[0]*(t[a]-t[b])+d[1]*(s[a]-s[b]));
  for(int c=0;c<NC;c++)d[c]*=x&&x<H?2.:1.;
 }
