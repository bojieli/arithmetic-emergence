#include <cuda_runtime.h>
#include <iostream>
#include <iomanip>
#include <vector>
#include <cmath>
using namespace std;
#define OK(x) do{auto rc=x;if(rc!=cudaSuccess){cerr<<cudaGetErrorString(rc)<<" line "<<__LINE__<<endl;exit(3);}}while(0)
constexpr double pi=3.141592653589793,K0=.20890894205034952,C=12*(1+K0),gamma0=.001;
struct Mode{double q,v,a,b,cell[5];};
struct Config{int probe;double dr,di,mix,sw,sv,source,bx,bw,sx;int M,W,n,full,mirror,test;double width,amp,phi,drive,v,K,H,h,filter;Mode modes[2];};
using Z=double4;
__device__ Z add(Z a,Z b){return {a.x+b.x,a.y+b.y,a.z+b.z,a.w+b.w};}
__device__ Z sub(Z a,Z b){return {a.x-b.x,a.y-b.y,a.z-b.z,a.w-b.w};}
__device__ Z mul(double t,Z a){return {t*a.x,t*a.y,t*a.z,t*a.w};}
__device__ double norm(Z a){return a.x*a.x+a.y*a.y+a.z*a.z+a.w*a.w;}
__device__ int wrap(int p,int m){return p<0?p+m:p>=m?p-m:p;}
__device__ int neighbor(int i,int x,int w,int d,int j,int M,int W){
 return j<2?i-x+wrap(x+(j==0?d:-d),M):x+M*wrap(w+(j==2?d:-d),W);
}
__device__ double profileF(Config c,int x){double v=(2*pi/c.M)*x;return cos(v)+c.mirror*sin(v);}
__device__ double lap(Config c,const double *a,int i,int x,int w){
 double u=a[i],tot=0;
 #pragma unroll
 for(int d=1;d<=5;d+=4){
   double sum=0;
   #pragma unroll
   for(int j=0;j<4;j++)sum+=u-a[neighbor(i,x,w,d,j,c.M,c.W)];
   tot+=(d==1?c.K:c.H)*sum;
 }
 return tot;
}
__device__ double maxblock(double a){
 __shared__ double t[8];int b=threadIdx.x;
 for(int j=16;j>0;j>>=1)a=fmax(a,__shfl_down_sync(0xffffffff,a,j));
 if((b%32)==0)t[b/32]=a;
 __syncthreads();
 double u=b<8?t[b]:0.;
 if(b<32)for(int j=16;j>0;j>>=1)u=fmax(u,__shfl_down_sync(0xffffffff,u,j));
 __syncthreads();return u;
}
__device__ double sumblock(double a){
 __shared__ double t[8];int b=threadIdx.x;
 for(int j=16;j>0;j>>=1)a+=__shfl_down_sync(0xffffffff,a,j);
 if((b%32)==0)t[b/32]=a;
 __syncthreads();
 double u=b<8?t[b]:0.;
 if(b<32)for(int j=16;j>0;j>>=1)u+=__shfl_down_sync(0xffffffff,u,j);
 __syncthreads();return u;
}
__device__ double nonlinear(double s){return s/sqrt(1.+s*s);}
__device__ double deriv(double s){double r=1./sqrt(1.+s*s);return r*r*r;}
__device__ double fifth(double s){return s*s*s*s*s;}
// m is the ordinary residual after subtracting the prescribed source-only solution.
__global__ void fields(Config c,double e,const double*m,const Z*u,Z*s,unsigned long long*peaks){
 int i=blockIdx.x*256+threadIdx.x;
 double bound=0.,drift=0.;
 if(i<c.M*c.W){
  int x=i%c.M,w=i/c.M;
  double field=c.drive*e*profileF(c,x),a=field*c.filter,b=m[i]+a-lap(c,m,i,x,w)/C;
  s[i]={b,nonlinear(b),a,nonlinear(a)};
  Z z=u[i];
  bound=abs(m[i]+field)+sqrt(z.x*z.x+z.y*z.y)+sqrt(z.z*z.z+z.w*z.w);
  drift=abs(m[i]);
  if(!isfinite(bound)||!isfinite(b))bound=1.e100;
 }
 double a=maxblock(bound),b=maxblock(drift);
 if(!threadIdx.x){atomicMax(peaks,(unsigned long long)__double_as_longlong(a));atomicMax(peaks+1,(unsigned long long)__double_as_longlong(b));}
}
template<bool full> __global__ void advance(Config c,double f,const Z*u,Z*p,const Z*s,double*force){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=c.M*c.W)return;
 int x=i%c.M,w=i/c.M;
 Z v=u[i],a=s[i];
 double r1=c.K*(2-2*cos(2*pi*(x%5)/5)),r2=c.K*(2-2*cos(4*pi*(x%5)/5));
 Z yl={r1*v.x,r1*v.y,r2*v.z,r2*v.w};
 Z L=yl,B=mul(2*a.y,yl);
 double M=.5*(r1*(v.x*v.x+v.y*v.y)+r2*(v.z*v.z+v.w*v.w)),M0=0,ord=0;
 #pragma unroll
 for(int h=0;h<3;h++){
  int d=h==0?1:h==1?5:4;
  if(full && h==2)continue;
  double l=h==0?c.K:h==1?c.H:0.,z=full?l:(h==0?.8*c.K:h==2?.2*c.K:0.);
  #pragma unroll
  for(int j=0;j<4;j++){
   int t=neighbor(i,x,w,d,j,c.M,c.W);
   Z dif=sub(v,u[t]);
   if(h<2)L=add(L,mul(l,dif));
   if(full||h!=1){
    Z b=s[t];double delta=a.x-b.x,base=a.z-b.z;
    B=add(B,mul(z*(a.y+b.y),dif));
    ord+=z*((a.y+b.y)*delta-(a.w+b.w)*base);
    M+=.5*z*(delta*delta+.5*norm(dif));M0+=.5*z*base*base;
   }
  }
 }
 double eps=1./c.n;
 force[i]=gamma0*(deriv(a.x)*M-deriv(a.z)*M0+ord)-eps*eps*eps*eps*(fifth(a.x)-fifth(a.z));
 p[i]=add(sub(mul(2.,v),p[i]),mul(.04,add(sub(mul(f,v),L),mul(gamma0,B))));
}
__global__ void neutral(Config c,double f,const double*m,double*prev,const double*force){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=c.M*c.W)return;
 int x=i%c.M,w=i/c.M;
 double a=f*m[i]-lap(c,m,i,x,w)+force[i]-lap(c,force,i,x,w)/C;
 prev[i]=2*m[i]-prev[i]+.04*a;
}
using V=double2;
__device__ V select(Z q,int b){return b?V{q.z,q.w}:V{q.x,q.y};}
__device__ V plus2(V a,V b){return {a.x+b.x,a.y+b.y};}
__device__ V minus2(V a,V b){return {a.x-b.x,a.y-b.y};}
__device__ V scale2(double a,V b){return {a*b.x,a*b.y};}
__device__ double dot2(V a,V b){return a.x*b.x+a.y*b.y;}
__device__ double cross2(V a,V b){return a.x*b.y-a.y*b.x;}
__device__ double taper(double h){
 return h>=3?0.:h<=2?1.:.5+.5*cos(pi*(h-2));
}
struct History{Z*u,*p,*s;double*m,*prev,*force;};
__global__ void launch(Config c,History a,int which){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=c.M*c.W)return;
 int x=i%c.M,w=i/c.M;
 a.m[i]=a.prev[i]=0;
 Z z={},p={};
 for(int r=0;r<2;r++){
  bool probe=r==c.probe;
  if(which<2&&probe!=(which==0))continue;
  Mode q=c.modes[r];
  double X=abs(remainder(x*c.h-(probe?0:c.bx),c.h*c.M))/c.sx;
  double W=remainder(w*c.h-(probe?0:c.bw),c.h*c.W);
  double scale=(probe?c.amp:c.source)*q.cell[x%5]*taper(X)*exp(-.5*X*X);
  double e=scale*exp(-.5*pow(W/c.width,2)),h=scale*exp(-.5*pow((W+c.h*q.v)/c.width,2));
  double co=cos(q.q*W),si=sin(q.q*W);
  double u=e*co,v=e*si,y=h*(co*q.a-si*q.b),g=h*(co*q.b+si*q.a);
  if(!probe){
    double left=sqrt(.5*(1.+c.mix)),right=sqrt(.5*(1.-c.mix));
    double g0=scale*exp(-.5*pow(W/c.sw,2));
    u=g0*(c.dr*co-c.di*si);v=g0*(c.dr*si+c.di*co);
    y=g0*(co*q.a-si*q.b);g=g0*(co*q.b+si*q.a);
  }
  if(!r){z.x=u;z.y=v;p.x=y;p.y=g;}else{z.z=u;z.w=v;p.z=y;p.w=g;}
 }
 a.u[i]=z;a.p[i]=p;
}
struct Short{double a[4];};
struct Long{double a[45];};
__global__ void charge(Config c,History source,Short*tmp){
 int i=blockIdx.x*256+threadIdx.x;
 Short o={};
 if(i<c.M*c.W){
   int x=i%c.M,w=i/c.M,r=1-c.probe;
   V src=select(source.u[i],r);
   o.a[0]=dot2(src,src);
   double dd[3]={};
   #pragma unroll
   for(int j=0;j<3;j++){
     int d=j==0?1:j==1?4:5;
     dd[j]=2*(1-cos(2*pi*(r+1)*(x%5)*d/5))*o.a[0];
     #pragma unroll
     for(int h=0;h<4;h++){
       V z=minus2(src,select(source.u[neighbor(i,x,w,d,h,c.M,c.W)],r));
       dd[j]+=.5*dot2(z,z);
     }
   }
   o.a[1]=c.K*(.8*dd[0]+.2*dd[1]);
   o.a[2]=c.K*dd[0]+c.H*dd[2];
   o.a[3]=cross2(src,select(source.p[i],r))/c.h;
 }
 for(int j=0;j<4;j++){
   double v=sumblock(o.a[j]);if(!threadIdx.x)tmp[blockIdx.x].a[j]=v;
 }
}
__global__ void templatefield(Config c,History source,History ref){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=c.M*c.W)return;
 int x=i%c.M,w=i/c.M;
 double g=ref.m[i]-lap(c,ref.m,i,x,w)/C;
 ref.s[i]={g,g,0.,0.};
 ref.force[i]=.5*gamma0*norm(source.u[i]);
}
// Isolated probe and source only. The joint wave is never read by this kernel.
template<bool full> __global__ void forecast(Config c,History probe,History src,Short*tmp){
 int i=blockIdx.x*256+threadIdx.x,r=c.probe;
 Short o={};
 if(i<c.M*c.W){
  int x=i%c.M,w=i/c.M;
  int ip=neighbor(i,x,w,5,0,c.M,c.W),im=neighbor(i,x,w,5,1,c.M,c.W);
  Z q=src.s[i];V z=select(probe.u[i],r);
  V B=scale2(.5*c.n,minus2(select(probe.u[ip],r),select(probe.u[im],r)));
  double a=cross2(z,select(probe.p[i],r))/c.h;
  o.a[0]=a*q.x;o.a[1]=a*.5*c.n*(src.s[ip].x-src.s[im].x);
  V force=scale2(2*q.y*c.K*(2-2*cos(2*pi*(r+1)*(x%5)/5)),z);
  #pragma unroll
  for(int k=0;k<2;k++){
    int d=k?(full?5:4):1;
    double l=full?(k?c.H:c.K):(k?.2:.8)*c.K;
    #pragma unroll
    for(int j=0;j<4;j++){
      int t=neighbor(i,x,w,d,j,c.M,c.W);
      V y=select(probe.u[t],r);
      force=plus2(force,scale2(l*(q.y+src.s[t].y),minus2(z,y)));
    }
  }
  o.a[2]=.5*gamma0*c.n*c.n*dot2(z,force);
  o.a[3]=-gamma0*c.n*c.n*dot2(B,force);
 }
 for(int j=0;j<4;j++){
  double h=sumblock(o.a[j]);if(!threadIdx.x)tmp[blockIdx.x].a[j]=h;
 }
}
__device__ double ordinary(History a,int i,int ip,int im,double n){
 return .5*n*(a.m[ip]-a.m[im])*a.prev[i];
}
__global__ void observe(Config c,int tick,History probe,History source,History joint,Long*temp){
 int i=blockIdx.x*256+threadIdx.x;
 Long o={};
 if(i<c.M*c.W){
  int x=i%c.M,w=i/c.M;
  int ip=neighbor(i,x,w,5,0,c.M,c.W),im=neighbor(i,x,w,5,1,c.M,c.W);
  for(int j=0;j<2;j++){
   int r=j?1-c.probe:c.probe;
   History a=j?source:probe;
   V z=select(a.u[i],r),p=select(a.p[i],r),y=select(joint.u[i],r),q=select(joint.p[i],r);
   V dz=scale2(.5*c.n,minus2(select(a.u[ip],r),select(a.u[im],r))),dy=scale2(.5*c.n,minus2(select(joint.u[ip],r),select(joint.u[im],r)));
   double*t=o.a+j*18;
   t[0]=cross2(z,p)/c.h;t[1]=cross2(y,q)/c.h;
   t[2]=dot2(dz,p)/c.h;t[3]=dot2(dy,q)/c.h;
   t[4]=.5*(cross2(z,q)-cross2(p,y))/c.h;t[5]=.5*(dot2(p,y)-dot2(z,q))/c.h;
   double co=cos(2*pi*x/c.M),si=sin(2*pi*x/c.M);
   t[6]=co*t[0];t[7]=si*t[0];t[8]=co*t[1];t[9]=si*t[1];
   double W0=(j?c.bw:0)+(j?c.sv:c.v)*tick*c.h;
   double X=abs(remainder(x*c.h-(j?c.bx:0),c.h*c.M))/c.sx;
   double W=remainder(w*c.h-W0,c.h*c.W);
   Mode m=c.modes[r];double g=m.cell[x%5]*taper(X)*exp(-.5*(X*X+pow(W/c.width,2)));
   V d={g*cos(W*m.q),g*sin(W*m.q)};
   t[10]=dot2(d,z);t[11]=cross2(d,z);t[12]=dot2(d,y);t[13]=cross2(d,y);
   co=cos(2*pi*w/c.W);si=sin(2*pi*w/c.W);
   t[14]=t[0]*co;t[15]=t[0]*si;t[16]=t[1]*co;t[17]=t[1]*si;
  }
  o.a[36]=2*ordinary(probe,i,ip,im,c.n)/c.h;
  o.a[37]=2*ordinary(source,i,ip,im,c.n)/c.h;
  o.a[38]=2*ordinary(joint,i,ip,im,c.n)/c.h;
  o.a[39]=joint.m[i]-probe.m[i]-source.m[i];
  int r=1-c.probe;
  V src=select(source.u[i],r),prev=select(source.p[i],r);
  int wp=neighbor(i,x,w,5,2,c.M,c.W),wm=neighbor(i,x,w,5,3,c.M,c.W);
  V dz=scale2(.5*c.n,minus2(select(source.u[wp],r),select(source.u[wm],r)));
  o.a[40]=dot2(dz,prev)/c.h;
  o.a[41]=dot2(src,src);
  double dd[3]={};
  for(int j=0;j<3;j++){
    int d=j==0?1:j==1?4:5;
    dd[j]=2*(1-cos(2*pi*(r+1)*(x%5)*d/5))*o.a[41];
    for(int h=0;h<4;h++){
      V z=minus2(src,select(source.u[neighbor(i,x,w,d,h,c.M,c.W)],r));
      dd[j]+=.5*dot2(z,z);
    }
  }
  o.a[42]=c.K*(.8*dd[0]+.2*dd[1]);
  o.a[43]=c.K*dd[0]+c.H*dd[2];
  o.a[44]=dot2(prev,prev);

 }
 for(int j=0;j<45;j++){
  double h=sumblock(o.a[j]);if(!threadIdx.x)temp[blockIdx.x].a[j]=h;
 }
}
template<int count,class R> __global__ void collapse(int n,const R*part,R*out){
 for(int j=0;j<count;j++){
  double p=0;
  for(int k=threadIdx.x;k<n;k+=256)p+=part[k].a[j];
  double y=sumblock(p);if(!threadIdx.x)out->a[j]=y;
 }
}
int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 cout<<setprecision(17);
 double f[4],e[4];
 for(double&x:f)cin>>x;for(double&x:e)cin>>x;
 int id,T;
 Config c={};
 while(cin>>id>>c.n>>c.M>>c.W>>T>>c.full>>c.probe>>c.width>>c.sx>>c.amp>>c.source>>c.bx>>c.bw>>c.v>>c.sv>>c.mix>>c.sw>>c.dr>>c.di){
  for(auto&r:c.modes){cin>>r.q>>r.v>>r.a>>r.b;for(double&t:r.cell)cin>>t;}
  int N=c.M*c.W,nb=(N+255)/256,steps=4*T*c.n;
  c.K=K0/(c.n*c.n);c.H=1+K0-c.K;c.h=.2/c.n;
  c.drive=0;c.filter=1;
  History a[3],ref={}; Short *tmp,*records,*extra,*densities;Long *part,*obs;
  unsigned long long*peaks;
  OK(cudaMalloc(&peaks,48));OK(cudaMemset(peaks,0,48));
  OK(cudaMalloc(&tmp,sizeof(Short)*nb));OK(cudaMalloc(&records,sizeof(Short)*(steps+1)));
  OK(cudaMalloc(&part,sizeof(Long)*nb));OK(cudaMalloc(&obs,sizeof(Long)*(T+1)));
  for(int i=0;i<3;i++){
   auto&z=a[i];
   for(Z**x:{&z.u,&z.p,&z.s})OK(cudaMalloc(x,sizeof(Z)*N));
   for(double**x:{&z.m,&z.prev,&z.force})OK(cudaMalloc(x,8ULL*N));
   launch<<<nb,256>>>(c,z,i);
  }
  OK(cudaMalloc(&densities,(steps+1)*sizeof(Short)));OK(cudaMalloc(&extra,(steps+1)*sizeof(Short)));
  OK(cudaMalloc(&ref.s,sizeof(Z)*N));
  for(double**p:{&ref.m,&ref.prev,&ref.force}){OK(cudaMalloc(p,8ULL*N));OK(cudaMemset(*p,0,8ULL*N));}
  for(int t=0;t<=steps;t++){
   for(int j=0;j<3;j++)fields<<<nb,256>>>(c,e[t%4],a[j].m,a[j].u,a[j].s,peaks+2*j);
   if(c.full)forecast<true><<<nb,256>>>(c,a[0],a[1],tmp);
   else forecast<false><<<nb,256>>>(c,a[0],a[1],tmp);
   collapse<4><<<1,256>>>(nb,tmp,records+t);
   charge<<<nb,256>>>(c,a[1],tmp);collapse<4><<<1,256>>>(nb,tmp,densities+t);templatefield<<<nb,256>>>(c,a[1],ref);
   if(c.full)forecast<true><<<nb,256>>>(c,a[0],ref,tmp);
   else forecast<false><<<nb,256>>>(c,a[0],ref,tmp);
   collapse<4><<<1,256>>>(nb,tmp,extra+t);
   if(t%(4*c.n)==0){
    observe<<<nb,256>>>(c,t,a[0],a[1],a[2],part);
    collapse<45><<<1,256>>>(nb,part,obs+t/(4*c.n));
   }
   if(t==steps)break;
   neutral<<<nb,256>>>(c,f[t%4],ref.m,ref.prev,ref.force);
   swap(ref.m,ref.prev);
   for(auto&z:a){
    if(c.full)advance<true><<<nb,256>>>(c,f[t%4],z.u,z.p,z.s,z.force);
    else advance<false><<<nb,256>>>(c,f[t%4],z.u,z.p,z.s,z.force);
    neutral<<<nb,256>>>(c,f[t%4],z.m,z.prev,z.force);
    swap(z.u,z.p);swap(z.m,z.prev);
   }
  }
  vector<Short> rates(steps+1);OK(cudaMemcpy(rates.data(),densities,(steps+1)*sizeof(Short),cudaMemcpyDeviceToHost));vector<Short> y(steps+1),a2(steps+1);OK(cudaMemcpy(a2.data(),extra,(steps+1)*sizeof(Short),cudaMemcpyDeviceToHost));vector<Long> z(T+1);double bounds[6];
  OK(cudaMemcpy(z.data(),obs,(T+1)*sizeof(Long),cudaMemcpyDeviceToHost));OK(cudaMemcpy(y.data(),records,(steps+1)*sizeof(Short),cudaMemcpyDeviceToHost));OK(cudaMemcpy(bounds,peaks,48,cudaMemcpyDeviceToHost));
  for(int i=0;i<=steps;i++){
   cout<<id<<" "<<i;
   for(double t:y[i].a)cout<<" "<<t;
   for(double t:a2[i].a)cout<<" "<<t;for(double t:rates[i].a)cout<<" "<<t;
   if(i%(4*c.n)==0){
    for(double t:bounds)cout<<" "<<t;
    for(double t:z[i/(4*c.n)].a)cout<<" "<<t;
   }
   cout<<"\n";
  }
  OK(cudaGetLastError());OK(cudaDeviceSynchronize());cout.flush();cerr<<id<<" done\n";
  for(auto&z:a){
   OK(cudaFree(z.u));OK(cudaFree(z.p));OK(cudaFree(z.s));
   OK(cudaFree(z.m));OK(cudaFree(z.prev));OK(cudaFree(z.force));
  }
  for(double*p:{ref.m,ref.prev,ref.force})OK(cudaFree(p));
  OK(cudaFree(densities));OK(cudaFree(extra));OK(cudaFree(ref.s));
  OK(cudaFree(peaks));OK(cudaFree(tmp));OK(cudaFree(records));OK(cudaFree(part));OK(cudaFree(obs));
 }
}
