__global__ void init(Config r,Z*u,const Z*X,const Z*W){
 int i=blockIdx.x*256+threadIdx.x;if(i>=r.N)return;
 Vertex l(i,r);
 // Gauge out the phase exp(-4 pi i x y /5) on the second harmonic.
 u[i]=(l.c%5?chi:1.)*(W[l.a]*X[l.b]*X[l.c]);
}
__device__ __forceinline__ double smooth(Config r,int i,const double*q){
 Vertex l(i,r);double L=0.,x=q[i];
 #pragma unroll
 for(int k=0;k<6;k++){
   int j=k<3?1:5,d=k%3;
   L+=(k<3?r.k:r.H)*(q[i+l.off(d,j,r)]+q[i+l.off(d,-j,r)]-2*x);
 }
 return x+L/C;
}
__global__ void prepare(Config r,const double*q,Z*S){
 int i=blockIdx.x*256+threadIdx.x;if(i>=r.N)return;
 double x=smooth(r,i,q);S[i]=Z{x,x/sqrt(1+x*x)};
}
template<bool coupled,bool source>
__device__ __forceinline__ Z force(Config r,int i,const Z*u,const Z*S,double*R){
 Vertex l(i,r);Z t=tw((3*l.c)%5),x=u[i],lap={},B={},s={};
 if(coupled)s=S[i];
 double M=0,J=0;
 #pragma unroll
 for(int k=0;k<(coupled?18:12);k++){
  int step=k<6?1:k<12?5:4,d=k%3,sign=k%6<3?1:-1;
  int j=i+l.off(d,sign*step,r);Z v=u[j];
  if(d==1&&step!=5)v=(sign*(step==1?1:-1)>0?t:bar(t))*v;
  Z diff=x-v;
  if(step!=4)lap=lap+(step==1?r.k:r.H)*diff;
  if(coupled&&step!=5){
    Z y=S[j];double g=r.k*(step==1?.8:.2),bs=g*(s.y+y.y);
    if(source){
      double ds=s.x-y.x;
      M+=.5*g*(ds*ds+.5*norm2(diff));J+=bs*ds;
    }
    B=B+bs*diff;
  }
 }
 if(coupled&&source){
   double a=1/sqrt(1+s.x*s.x),s2=s.x*s.x*r.e*r.e;
   R[i]=r.g*(M*a*a*a+J)-s.x*s2*s2;
 }
 return r.g*B-lap;
}
__global__ void previous(Config r,const Z*u,Z*p,int*bad){
 int i=blockIdx.x*256+threadIdx.x;if(i>=r.N)return;
 Z x=u[i],v=Z{1.,r.alpha*r.h}*x+.02*force<false,false>(r,i,u,nullptr,nullptr);
 p[i]=v;
 if(!(norm2(x)*r.e*r.e<=1 && norm2(v)*r.e*r.e<=1))atomicMin(bad,0);
}
template<bool coupled>
__global__ void update(Config r,double f,int tick,const Z*u,Z*p,const double*q,double*h,const Z*S,double*R,int*bad){
 int i=blockIdx.x*256+threadIdx.x;if(i>=r.N)return;
 Z x=u[i];
 Z next=(2.*x-p[i])+.04*(f*x+force<coupled,true>(r,i,u,S,R));
 p[i]=next;
 if(coupled)h[i]=2*q[i]-h[i]+.04*(C*(S[i].x-q[i])+f*q[i]);
 else if(!(r.e*r.e*norm2(next)<=1))atomicMin(bad,tick+1);
}
__global__ void finish(Config r,int tick,const double*R,double*h,const Z*p,int*bad){
 int i=blockIdx.x*256+threadIdx.x;if(i>=r.N)return;
 double x=h[i]+.04*smooth(r,i,R);
 h[i]=x;
 if(!(r.e*(fabs(x)+sqrt(norm2(p[i])))<=1))atomicMin(bad,tick+1);
}
constexpr int F=10;
struct Row{double y[F];};
