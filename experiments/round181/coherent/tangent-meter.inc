__global__ void measure(const Z*p,const Z*prev,const Z*r,const Z*old,const Z*u,const Z*prior,const Z*v,double*partial,int center){
 int k=blockIdx.x*BS+threadIdx.x;
 double d[NC]={};
 if(k<V){
  int x=k%M,y=k/M%n,w=k/M/n;
  int pos=cent(wrap(w-center));
  d[0]=mag(p[k]);d[1]=mag(r[k]);d[2]=mag(r[k]+u[k]);d[3]=mag(v[k]);d[4]=mag(u[k]);
  d[5]=cross(p[k],prev[k])/.2;
  d[6]=(cross(r[k],prev[k])+cross(p[k],old[k]))/.2;
  d[7]=(cross(u[k],prev[k])+cross(p[k],prior[k]))/.2;
  for(int i=0;i<3;i++)d[8+i]=d[5+i]*.2*pos;
  #pragma unroll
  for(int h=0;h<4;h++){
   int step=jump(h),j=neighbor(x,y,w,2,step);
   double a=.1*freeweight(h)*(cent(wrap(wrap(w+step)-center))-pos);
   d[11]+=a*cross(p[k],p[j]);
   d[12]+=a*(cross(r[k],p[j])+cross(p[k],r[j]));
   d[13]+=a*(cross(u[k],p[j])+cross(p[k],u[j]));
  }
  for(int c=0;c<NC;c++)d[c]*=x&&x<H?2.:1.;
 }
