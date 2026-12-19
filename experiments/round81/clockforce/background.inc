__device__ int fold(int x,int n){
 int a=x<0?-x:x;if(a>=n)a-=n;return a<=n/2?a:n-a;
}
__device__ int idx(int x,int y,int w,int n){
 int m=n/2+1;
 return (fold(w,n)*m+fold(y,n))*m+fold(x,n);
}
__global__ void start(int n,int bg,double strength,double norm,double*u,double*p,double*src){
 int m=n/2+1,j=blockIdx.x*256+threadIdx.x;
 if(j>=m*m*m)return;
 int x=j%m,y=j/m%m,z=j/(m*m);
 double r2=.04*(x*x+y*y+z*z);
 double s=r2<=64?exp(-r2/5.12)/norm:0.;
 src[j]=strength*(s-1./(.008*n*n*n));
 u[j]=p[j]=((x+y+z)%2?-A:A)*bg;
}
__global__ void relax(int n,double*u,double*p,double*src,double level){
 int m=n/2+1,j=blockIdx.x*256+threadIdx.x;
 if(j>=m*m*m)return;
 int x=j%m,y=j/m%m,w=j/(m*m);
 double q=u[j],lap=0;
 for(int t=1;t<=5;t+=4){
  double d=0;
  for(int a=-t;a<=t;a+=2*t){
   d+=u[idx(x+a,y,w,n)]-q;
   d+=u[idx(x,y+a,w,n)]-q;
   d+=u[idx(x,y,w+a,n)]-q;
  }
  lap+=(t==1?K:1.)*d;
 }
 p[j]=advance(q,p[j],acc(q,lap)+level*src[j]);
}
__global__ void logbg(Config c,const double*u,double2*track,int tick){
 int i=blockIdx.x*256+threadIdx.x;if(i>=c.n)return;
 double a=u[idx(-c.bx,0,i-c.bw,c.m)];
 double b=(u[idx(1-c.bx,0,i-c.bw,c.m)]-u[idx(-1-c.bx,0,i-c.bw,c.m)])/.4;
 double2& dest=track[i+(tick/8)*c.n];
 if(tick%8==0)dest=make_double2(a/8,b/8);
 else{dest.x+=a/8;dest.y+=b/8;}
}
