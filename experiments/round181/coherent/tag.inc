using Z=double2;
__device__ Z operator+(Z a,Z b){return {a.x+b.x,a.y+b.y};}
__device__ Z operator-(Z a,Z b){return {a.x-b.x,a.y-b.y};}
__device__ Z operator*(double a,Z b){return {a*b.x,a*b.y};}
__device__ double cross(Z a,Z b){return a.x*b.y-a.y*b.x;}
__device__ double mag(Z a){return a.x*a.x+a.y*a.y;}
__global__ void tag(const double*q,const double*p,Z*a,Z*b,Z*c,double re,double im){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 double x,y,w,h;harmonic(q,k,x,y);harmonic(p,k,w,h);
 a[k]=a[k]+Z{re*x+im*y,re*y-im*x};
 b[k]=b[k]+Z{re*w+im*h,re*h-im*w};
 c[k]=c[k]+Z{re*x-im*y,re*y+im*x};
}
__global__ void measure(const Z*a,const Z*b,const Z*c,const Z*p,const Z*prev,const Z*r,double*partial,int center){
 int k=blockIdx.x*BS+threadIdx.x;
 double d[NC]={};
 if(k<V){
  int x=k%M,w=k/M/n;
  int pos=cent(wrap(w-center));
  d[0]=mag(p[k]);d[1]=mag(a[k]-p[k]);d[2]=mag(c[k]-r[k]);d[3]=mag(r[k]);
  d[4]=cross(p[k],prev[k])/.2;d[5]=cross(a[k],b[k])/.2;
  d[6]=d[4]*.2*pos;d[7]=d[5]*.2*pos;
  for(int h=0;h<4;h++){
   int step=h==0?1:h==1?-1:h==2?5:-5;
   int j=k+M*n*(wrap(w+step)-w);
   double t=.1*(h<2?K:W5)*(cent(wrap(wrap(w+step)-center))-pos);
   d[8]+=t*cross(p[k],p[j]);d[9]+=t*cross(a[k],a[j]);
  }
  for(int i=0;i<NC;i++)d[i]*=x&&x<H?2.:1.;
 }
