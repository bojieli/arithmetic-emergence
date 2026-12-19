__device__ inline double F(double a){return a+.5*a*a;}
__device__ inline int wrap(int a,int n){return a<0?a+n:(a>=n?a-n:a);}
template<bool diag> __device__ inline void act(int i,const double* q,double* p,double* out,int n,double h,double mu2,double kick,double drift,double* buf){
 int x=i/(n*5),w=i/5%n,z=i%5,off=i-z;
 double X=(x-n/2)*h,W=(w-n/2)*h;
 double a=q[i],u=p[i],v=F(a),s=0;
 for(int j=0;j<5;j++)s+=q[off+j]*.2;
 double m=(6*v-F(q[off+(z+x%5)%5])-F(q[off+(z+5-x%5)%5]))/8;
 double g=0,A=0,B=0,dA=0,dB=0;
 const int D[9]={1,4,6,9,11,14,16,5,10};
 const int C[7]={73920,13860,-9240,-2464,2016,264,-231};
 #pragma unroll
 for(int j=0;j<9;j++){
    double c=j<7?-C[j]/625000.:(j==7?-16.:1.)/(300*h*h);
    #pragma unroll
    for(int axis=0;axis<2;axis++){
       int r=axis?w:x,step=axis?5:5*n;
       #pragma unroll
       for(int sign=-1;sign<=1;sign+=2){
          int dif=wrap(r+sign*D[j],n)-r,k=i+dif*step;
          double b=q[k],v2=F(b);
          if(j<7)m+=c*v2;else g+=c*(b-a);
          if(diag){
             double dx=axis?0:h*dif,dw=axis?h*dif:0;
             double y=.5*c*(j<7?(1+a)*v2:b);
             double dq=(X+dx)*p[k];
             double dy=.5*c*(j<7?X*u*v2+(1+a)*(1+b)*dq:dq);
             A+=dx*y;B+=dw*y;dA+=dx*dy;dB+=dw*dy;
          }
       }
    }
 }
 double f=(1+a)*m+g+mu2*s;
 if(!diag){
    double pp=u-kick*f;p[i]=pp;out[i]=a+drift*pp;
 }else{
    long l=(long)n*n*5;
    double e=.5*(u*u+v*m+a*g+mu2*a*s);
    double rot=W*A-X*B;
    buf[i]=e;buf[l+i]=W*e;buf[2*l+i]=u*A;buf[3*l+i]=u*rot;
    buf[4*l+i]=-(X*f+A)*rot+u*(W*dA-X*dB);
    buf[5*l+i]=(abs(X)>=.4*n*h||abs(W)>=.4*n*h)?a*a+u*u:0;
 }
}
extern "C" __global__ void advance(const double*q,double*p,double*out,int n,double h,double mu2,double kick,double drift){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i<n*n*5)act<false>(i,q,p,out,n,h,mu2,kick,drift,nullptr);
}
extern "C" __global__ void observe(const double*q,double*p,double*buf,int n,double h,double mu2){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i<n*n*5)act<true>(i,q,p,nullptr,n,h,mu2,0,0,buf);
}
