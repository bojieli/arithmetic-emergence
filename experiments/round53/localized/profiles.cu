#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#define CHECK(x) do {cudaError_t z=(x);if(z!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(z));exit(1);}}while(0)
double force(double x){return x==0?0:x*(.1*log(x*x)-1.3);}
double osc(double t){
    int n=ceil(abs(t)*256)+1;
    double h=t/n,a=1,b=0;
    for(int i=0;i<n;i++){
        double k=force(a),l=force(a+h*b/2),m=force(a+h*(b+h*k/2)/2),p=force(a+h*(b+h*l/2));
        a+=h*(b+h*(k+l+m)/6);
        b+=h*(k+2*l+2*m+p)/6;
    }return a;
}
#include <algorithm>
#include <map>
#include <tuple>
constexpr double TAU=6.283185307179586476925286766559;
__host__ __device__ double cell(int i,int mode){
 if(mode==3||i%5==0)return 1.;
 return (i%5==1||i%5==4)?.483223994571686:.1348099941782089;
}
struct Graph{
 int m,h,n,g;double dt,H;
 __device__ int id(int x,int y,int w){return ((w*h+y)*m+x)*5;}
 __device__ double rhs(int i,const double* u,double& e){
   int r=i%5,k=i/5,x=k%m,y=k/m%h,w=k/(m*h);
   int a=5*m,b=a*h,N=n*b;
   bool flat=(g>=2);
   int j=flat?int(y==h/2-1):x%5;
   int l=flat?int(y==h/2):x%5;
   int J=flat?int(y>=h/2-5&&y<h/2):0;
   int L=flat?int(y>=h/2&&y<h/2+5):0;
   int offsets[12]={x==m-1?5-a:5,x?-5:a-5,(y==h-1?a-b:a)+(r+j)%5-r,(y?-a:b-a)+(r+5-l)%5-r,w==n-1?b-N:b,w?-b:N-b,
      x>=m-5?25-a:25,x<5?a-25:-25,(y>=h-5?5*a-b:5*a)+(r+J)%5-r,(y<5?b-5*a:-5*a)+(r+5-L)%5-r,
      w>=n-5?5*b-N:5*b,w<5?N-5*b:-5*b};
   double q=u[i],s=0;e=0;
   for(int o=0;o<12;o++){
      double weight=o<6?.25:(g==1?0.:1./(H*H));
      double d=u[i+offsets[o]]-q;
      s+=weight*d;e+=weight*d*d;
   }
   double z=.1*log(fmax(q*q,1e-100));
   e=e*.5+q*q*(1.1-z);
   return s+(-1+z)*q;
 }
};
__global__ void update(Graph graph,const double* u,double* p,int N){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=N)return;
 double e;p[i]=2*u[i]-p[i]+graph.dt*graph.dt*graph.rhs(i,u,e);
}
struct Moment{double e,z,xc,xs,wc,ws;};
struct Obs{double x,w,energy,tag,coreE,coreZ,angleC,absC,angleD,absD;};
__device__ double sum256(double v){
 __shared__ double part[8];int i=threadIdx.x;
 for(int k=16;k;k/=2)v+=__shfl_down_sync(0xffffffff,v,k);
 if(i%32==0)part[i/32]=v;
 __syncthreads();
 v=(i<8)?part[i]:0;
 if(i<32)for(int k=16;k;k/=2)v+=__shfl_down_sync(0xffffffff,v,k);
 __syncthreads();
 return v;
}
__global__ void moments(Graph g,const double*u,const double*p,double2* weights,Moment* partial,int sign){
 int k=blockIdx.x*256+threadIdx.x;
 double e=0,z=0,xc=0,xs=0,wc=0,ws=0;
 if(k<g.m*g.h*g.n){
   double A=0,P=0,D=0;
   for(int i=5*k;i<5*k+5;i++){
      double E,f=g.rhs(i,u,E),q=u[i],v=(2*q-2*p[i]+g.dt*g.dt*f)/(2*g.dt);
      e+=E+v*v;A+=q;P+=v;D+=q*q+v*v;
   }
   z=D-(A*A+P*P)/5;
   weights[k]=make_double2(e,sign?weights[k].x:e);
   sincos(TAU*(k%g.m)/g.m,&xs,&xc);
   sincos(TAU*(k/(g.m*g.h))/g.n,&ws,&wc);
 }
 Moment m;
 m.e=sum256(e);m.z=sum256(z);m.xc=sum256(e*xc);m.xs=sum256(e*xs);m.wc=sum256(e*wc);m.ws=sum256(e*ws);
 if(!threadIdx.x)partial[blockIdx.x]=m;
}
struct Center{double x,w;};
__global__ void reduce_center(Graph g,const Moment*part,int nb,Center*center){
 int i=threadIdx.x; Moment a={};
 for(int j=i;j<nb;j+=256){Moment b=part[j];a.xc+=b.xc;a.xs+=b.xs;a.wc+=b.wc;a.ws+=b.ws;}
 double xc=sum256(a.xc),xs=sum256(a.xs),wc=sum256(a.wc),ws=sum256(a.ws);
 if(!i)*center={g.m*atan2(xs,xc)/TAU,g.n*atan2(ws,wc)/TAU};
}
constexpr int bins=201,quantity=6,nvec=2*(quantity+2*bins);
struct Profile{double data[nvec];};
__global__ void profile(Graph g,const double*u,const double*p,const double*v,const double*q,const double2*weights,const Center*cen,double dx,double dw,Profile*out){
 __shared__ double sums[nvec];
 for(int j=threadIdx.x;j<nvec;j+=256)sums[j]=0;
 __syncthreads();
 int k=blockIdx.x*256+threadIdx.x;
 if(k<g.m*g.h*g.n){
   double X=cen[0].x+.5*remainder(cen[1].x-cen[0].x,double(g.m)),W=cen[0].w+.5*remainder(cen[1].w-cen[0].w,double(g.n));
   double h=g.H*.2;
   double x=h*remainder(k%g.m-X,double(g.m)),y=h*remainder(double((k/g.m)%g.h),double(g.h)),w=h*remainder(k/(g.m*g.h)-W,double(g.n));
   double r=x*x+y*y+w*w,along=dx*x+dw*w,rr=fmax(0.,r-along*along);
   int ir=min(bins-1,max(0,int(ceil(sqrt(r)*10-1e-10))-1)),it=min(bins-1,max(0,int(ceil(sqrt(rr)*10-1e-10))-1));
   bool edge=fabs(x)>=.425*h*g.m||fabs(y)>=.425*h*g.h||fabs(w)>=.425*h*g.n;
   double A=0,P=0,du[5],dt[5],Z=0;
   for(int j=0;j<5;j++){
      int i=5*k+j;
      double e=0,d=u[i]-v[i],f=g.rhs(i,u,e),F=g.rhs(i,v,e),s=(2*d-2*(p[i]-q[i])+g.dt*g.dt*(f-F))/(2*g.dt);
      A+=d;P+=s;du[j]=d;dt[j]=s;
   }
   for(int j=0;j<5;j++){double d=du[j]-A/5,s=dt[j]-P/5;Z+=d*d+s*s;}
   for(int mode=0;mode<2;mode++){
     double a=mode?Z:.5*(weights[k].x+weights[k].y);
     double*base=sums+mode*(quantity+2*bins);
     atomicAdd(base,a);atomicAdd(base+1,a*r);atomicAdd(base+2,a*rr);atomicAdd(base+3,a*along*along);
     if(edge)atomicAdd(base+4,a);if(r<=25.000000001)atomicAdd(base+5,a);
     atomicAdd(base+quantity+ir,a);atomicAdd(base+quantity+bins+it,a);
   }
 }
 __syncthreads();
 for(int j=threadIdx.x;j<nvec;j+=256)if(sums[j]>0)atomicAdd(out->data+j,sums[j]);
}
__global__ void init(Graph g,const double*amp,double* u,int axis,double v,double eps,double t){
 int k=blockIdx.x*256+threadIdx.x;if(k>=g.m*g.h*g.n)return;
 int x=k%g.m,y=k/g.m%g.h,w=k/(g.m*g.h),X=x>g.m/2?x-g.m:x,Y=y>g.h/2?y-g.h:y,W=w>g.n/2?w-g.n:w;
 double h=g.H*.2,c2=1+.25*h*h,gamma=1/sqrt(1-v*v/c2),dx=axis==0?0:axis==1?1:sqrt(.5),dw=axis==1?0:axis==0?1:sqrt(.5);
 double Q=h*(dx*X+dw*W),S=gamma*(t-v*Q/c2),delta=gamma*(Q-v*t)-Q,U=h*X+dx*delta,V=h*W+dw*delta;
 double env=exp(-.05*(U*U+h*h*Y*Y+V*V)/c2);
 int key=axis==0?W:axis==1?X:X+W;
 double a=env*amp[key+g.m+g.n],d=eps*env*cell(x,0),F=sqrt(1.3+.25*1.0335520108566278);
 for(int r=0;r<5;r++)u[5*k+r]=a+d*cos(TAU*r/5+F*S);
}
void run(int m,int h,int n,int axis,double H){
 int L=m*h*n,N=5*L,nb=(L+255)/256,T=lround(600/H),skip=lround(60/H);
 double dt=.2*H,v=.35,eps=.004,micro=.2*H,c2=1+.25*micro*micro,gamma=1/sqrt(1-v*v/c2);
 double dx=axis==0?0:axis==1?1:sqrt(.5),dw=axis==1?0:axis==0?1:sqrt(.5);
 Graph graph{m,h,n,0,dt,H};
 size_t freeB,totalB;CHECK(cudaMemGetInfo(&freeB,&totalB));
 size_t demand=32ULL*N+sizeof(double2)*L+sizeof(Moment)*nb+1024ULL*1024*1024;
 fprintf(stderr,"start %d %d %d axis%d H%.2f alloc+1GiB %zu MiB free %zu MiB\n",m,h,n,axis,H,demand>>20,freeB>>20);
 if(demand>freeB)exit(3);
 double *ua[2],*pa[2],*oscbuf; Moment*part;double2*weights;Profile*out;Center*centers;
 CHECK(cudaMalloc(&weights,sizeof(double2)*L));CHECK(cudaMalloc(&part,sizeof(Moment)*nb));
 CHECK(cudaMalloc(&out,sizeof(Profile)*11));CHECK(cudaMemset(out,0,sizeof(Profile)*11));
 CHECK(cudaMalloc(&centers,sizeof(Center)*22));
 for(int j=0;j<2;j++){CHECK(cudaMalloc(&ua[j],8ULL*N));CHECK(cudaMalloc(&pa[j],8ULL*N));}
 std::vector<double>amp(2*(m+n)+1);CHECK(cudaMalloc(&oscbuf,8*amp.size()));
 for(int j=0;j<2;j++){
   double t=-dt*j;
   int bound=axis==0?n/2:axis==1?m/2:(m+n)/2;
   for(int k=-bound;k<=bound;k++)amp[k+m+n]=osc(gamma*(t-v*(axis==2?sqrt(.5):1.)*micro*k/c2));
   CHECK(cudaMemcpy(oscbuf,amp.data(),8*amp.size(),cudaMemcpyHostToDevice));
   for(int sign=0;sign<2;sign++)init<<<nb,256>>>(graph,oscbuf,j?pa[sign]:ua[sign],axis,v,sign?-eps:eps,t);
 }
 for(int t=0;t<=T;t++){
   if(t%skip==0){
     int k=t/skip;
     for(int j=0;j<2;j++){
       moments<<<nb,256>>>(graph,ua[j],pa[j],weights,part,j);
       reduce_center<<<1,256>>>(graph,part,nb,centers+2*k+j);
     }
     profile<<<nb,256>>>(graph,ua[0],pa[0],ua[1],pa[1],weights,centers+2*k,dx,dw,out+k);
   }
   if(t<T)for(int j=0;j<2;j++){
     update<<<(N+255)/256,256>>>(graph,ua[j],pa[j],N);std::swap(ua[j],pa[j]);
   }
 }
 CHECK(cudaGetLastError());
 std::vector<Profile> data(11);std::vector<Center> pos(22);
 CHECK(cudaMemcpy(data.data(),out,11*sizeof(Profile),cudaMemcpyDeviceToHost));
 CHECK(cudaMemcpy(pos.data(),centers,22*sizeof(Center),cudaMemcpyDeviceToHost));
 CHECK(cudaFree(weights));CHECK(cudaFree(part));CHECK(cudaFree(centers));CHECK(cudaFree(out));CHECK(cudaFree(oscbuf));
 for(int j=0;j<2;j++){CHECK(cudaFree(ua[j]));CHECK(cudaFree(pa[j]));}
 double X=0,W=0;
 for(int k=0;k<11;k++){
   double x=pos[2*k].x+.5*remainder(pos[2*k+1].x-pos[2*k].x,m),w=pos[2*k].w+.5*remainder(pos[2*k+1].w-pos[2*k].w,n);
   X+=remainder(x-X,m);W+=remainder(w-W,n);
   printf("%d %d %d %d %.2f %d %.16g %.16g",m,h,n,axis,H,k*12,micro*X,micro*W);
   for(double v:data[k].data)printf(" %.16g",v);puts("");
 }
 fflush(stdout);fprintf(stderr,"done %d %d %d axis%d H%.2f\n",m,h,n,axis,H);
}
int main(int argc,char**argv){
 int count;CHECK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 for(int i=1;i+4<argc;i+=5)run(atoi(argv[i]),atoi(argv[i+1]),atoi(argv[i+2]),atoi(argv[i+3]),atof(argv[i+4]));
}
