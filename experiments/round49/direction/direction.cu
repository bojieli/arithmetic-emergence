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
struct Graph{
 int m,h,n,g;
 __device__ int id(int x,int y,int w){return ((w*h+y)*m+x)*5;}
 __device__ double rhs(int i,const double* u,double& e){
   int r=i%5,k=i/5,x=k%m,y=k/m%h,w=k/(m*h);
   int a=5*m,b=a*h,N=n*b;
   int j=g==0?x%5:g==2?int(x%5!=0):int(y==h/2-1);
   int l=g==0?x%5:g==2?int(x%5!=0):int(y==h/2);
   int offsets[6]={x==m-1?5-a:5,x?-5:a-5,(y==h-1?a-b:a)+(r+j)%5-r,(y?-a:b-a)+(r+5-l)%5-r,w==n-1?b-N:b,w?-b:N-b};
   double q=u[i],s=0; e=0;
   for(int d:offsets){double v=u[i+d];s+=v;e+=(v-q)*(v-q);}
   double z=.1*log(fmax(q*q,1e-100));
   e=e*.5+q*q*(1.1-z);
   return s+(-7+z)*q;
 }
};
__global__ void update(Graph graph,const double* u,double* p,int N){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=N)return;
 double e;p[i]=2*u[i]-p[i]+.04*graph.rhs(i,u,e);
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
__global__ void moments(Graph g,const double*u,const double*p,double2* weights,Moment* partial){
 int k=blockIdx.x*256+threadIdx.x;
 double e=0,z=0,xc=0,xs=0,wc=0,ws=0;
 if(k<g.m*g.h*g.n){
   double A=0,P=0,D=0;
   for(int i=5*k;i<5*k+5;i++){
      double E,f=g.rhs(i,u,E),q=u[i],v=(2*q-2*p[i]+.04*f)/.4;
      e+=E+v*v;A+=q;P+=v;D+=q*q+v*v;
   }
   z=D-(A*A+P*P)/5;
   weights[k]=make_double2(e,z);
   sincos(TAU*(k%g.m)/g.m,&xs,&xc);
   sincos(TAU*(k/(g.m*g.h))/g.n,&ws,&wc);
 }
 Moment m;
 m.e=sum256(e);m.z=sum256(z);m.xc=sum256(e*xc);m.xs=sum256(e*xs);m.wc=sum256(e*wc);m.ws=sum256(e*ws);
 if(!threadIdx.x)partial[blockIdx.x]=m;
}
__device__ double cubic(int i,double u){
 double a=1;for(int k=-1;k<=2;k++)if(i!=k)a*=(u-k)/(i-k);return a;
}
__global__ void readout(Graph g,const double*u,const double*p,const double2*weights,const Moment*part,int nb,Obs*obs,double eps){
 int i=threadIdx.x; Moment a={};
 for(int j=i;j<nb;j+=256){Moment b=part[j];a.e+=b.e;a.z+=b.z;a.xc+=b.xc;a.xs+=b.xs;a.wc+=b.wc;a.ws+=b.ws;}
 double H=sum256(a.e),Z=sum256(a.z),xc=sum256(a.xc),xs=sum256(a.xs),wc=sum256(a.wc),ws=sum256(a.ws);
 __shared__ double X,W;
 if(!i){X=g.m*atan2(xs,xc)/TAU;W=g.n*atan2(ws,wc)/TAU;}
 __syncthreads();
 double e=0,z=0;int x0=floor(X),w0=floor(W);
 for(int k=i;k<1331;k+=256){
   int x=x0+(k%11)-5,y=(k/11)%11-5,w=w0+(k/121)-5;
   if((X-x)*(X-x)+y*y+(W-w)*(W-w)<=25.000000001){
     double2 q=weights[g.id((x+g.m)%g.m,(y+g.h)%g.h,(w+g.n)%g.n)/5];e+=q.x;z+=q.y;
   }
 }
 double E=sum256(e),Q=sum256(z);
 if(i==0){
   double cr=0,ci=0,dr=0,di=0;
   for(int l=-1;l<=2;l++)for(int j=-1;j<=2;j++){
     int base=g.id((x0+j+g.m)%g.m,0,(w0+l+g.n)%g.n);
     double wt=cubic(j,X-x0)*cubic(l,W-w0);
     for(int r=0;r<5;r++){
       int k=base+r;double E0,f=g.rhs(k,u,E0),q=u[k],v=(2*q-2*p[k]+.04*f)/.4;
       cr+=wt*q/5;ci-=wt*v/(5*sqrt(1.3));dr+=wt*q*cos(TAU*r/5);di-=wt*q*sin(TAU*r/5);
     }
   }
   *obs={X,W,H,Z,E/H,Q/Z,atan2(ci,cr),hypot(ci,cr),atan2(di,dr),hypot(di,dr)/(2.5*fabs(eps))};
 }
}
void run(int m,int h,int n,int T,int mode,int axis,double v,double eps){
 Graph graph{m,h,n,mode};
 int L=m*h*n,N=5*L,nb=(L+255)/256;
 double *u,*p;Moment*part;double2*weights;Obs*out;
 CHECK(cudaMalloc(&u,8ULL*N));CHECK(cudaMalloc(&p,8ULL*N));CHECK(cudaMalloc(&weights,sizeof(double2)*L));
 CHECK(cudaMalloc(&part,sizeof(Moment)*nb));CHECK(cudaMalloc(&out,sizeof(Obs)*(T+1)));
 double B=TAU/5,A=(mode==3?0:B),b=hypot(.1,A/2),F=sqrt(1+2*b+.1);
 double g=1/sqrt(1-v*v),dx=axis==0?0:axis==1?1:sqrt(.5),dw=axis==1?0:axis==0?1:sqrt(.5);
 std::vector<double> temp(N),amp(2*(m+n)+1);
 for(int j=0;j<2;j++){
   double t=-j*.2;
   static std::map<std::tuple<double,double>,double> cache;
   int bound=axis==0?n/2:axis==1?m/2:(m+n)/2;
   for(int k=-bound;k<=bound;k++){
      double S=g*(t-v*(axis==2?sqrt(.5):1.)*k);
      auto id=std::make_tuple(v,S);
      auto i=cache.find(id);
      amp[k+m+n]=i==cache.end()?(cache[id]=osc(S)):i->second;
   }
   for(int w=0;w<n;w++)for(int y=0;y<h;y++)for(int x=0;x<m;x++){
     int X=x>m/2?x-m:x,Y=y>h/2?y-h:y,W=w>n/2?w-n:w;
     int key=axis==0?W:axis==1?X:X+W;
     double q=dx*X+dw*W,S=g*(t-v*q),delta=g*(q-v*t)-q,U=X+dx*delta,V=W+dw*delta;
     double a=exp(-.05*(U*U+Y*Y+V*V))*amp[key+m+n],d=eps*exp(-.5*(b*(U*U+Y*Y)+.1*V*V));
     for(int r=0;r<5;r++)temp[5*((w*h+y)*m+x)+r]=a+d*cos(B*r+F*S-.5*A*(X+dx*v*t)*Y);
   }
   CHECK(cudaMemcpy(j?p:u,temp.data(),8ULL*N,cudaMemcpyHostToDevice));
 }
 for(int t=0;t<=5*T;t++){
   if(t%5==0){
     moments<<<nb,256>>>(graph,u,p,weights,part);
     readout<<<1,256>>>(graph,u,p,weights,part,nb,out+t/5,eps);
   }
   if(t<5*T){update<<<(N+255)/256,256>>>(graph,u,p,N);std::swap(u,p);}
 }
 CHECK(cudaGetLastError());
 std::vector<Obs> obs(T+1);CHECK(cudaMemcpy(obs.data(),out,(T+1)*sizeof(Obs),cudaMemcpyDeviceToHost));
 CHECK(cudaFree(u));CHECK(cudaFree(p));CHECK(cudaFree(weights));CHECK(cudaFree(part));CHECK(cudaFree(out));
 double X=0,W=0;
 for(int t=0;t<=T;t++){
   Obs o=obs[t]; X+=remainder(o.x-X,m);W+=remainder(o.w-W,n);
   printf("%d %d %d %d %d %.1f %.3f %d %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g\n",m,h,n,mode,axis,v,eps,t,X,W,o.energy,o.tag,o.coreE,o.coreZ,o.angleC,o.absC,o.angleD,o.absD);
 }
 fflush(stdout);fprintf(stderr,"done %d %d %d %.1f %.3f\n",m,mode,axis,v,eps);
}
int main(int argc,char**argv){
 int c;CHECK(cudaGetDeviceCount(&c));if(c!=1)return 2;
 cudaDeviceProp p;CHECK(cudaGetDeviceProperties(&p,0));fprintf(stderr,"CUDA device 0 %s\n",p.name);
 for(int i=1;i+7<argc;i+=8)run(atoi(argv[i]),atoi(argv[i+1]),atoi(argv[i+2]),atoi(argv[i+3]),atoi(argv[i+4]),atoi(argv[i+5]),atof(argv[i+6]),atof(argv[i+7]));
}
