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
 int m,h,n,g;double dt;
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
      double weight=o<6?.25:(g==1?0.:1.);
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
__global__ void moments(Graph g,const double*u,const double*p,double2* weights,Moment* partial){
 int k=blockIdx.x*256+threadIdx.x;
 double e=0,z=0,xc=0,xs=0,wc=0,ws=0;
 if(k<g.m*g.h*g.n){
   double A=0,P=0,D=0;
   for(int i=5*k;i<5*k+5;i++){
      double E,f=g.rhs(i,u,E),q=u[i],v=(2*q-2*p[i]+g.dt*g.dt*f)/(2*g.dt);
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
 for(int k=i;k<132651;k+=256){
   int x=x0+(k%51)-25,y=(k/51)%51-25,w=w0+(k/2601)-25;
   if((X-x)*(X-x)+y*y+(W-w)*(W-w)<=625.000000001){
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
       int k=base+r;double E0,f=g.rhs(k,u,E0),q=u[k],v=(2*q-2*p[k]+g.dt*g.dt*f)/(2*g.dt);
       cr+=wt*q/5;ci-=wt*v/(5*sqrt(1.3));
     }
   }
   double norm=0;
   for(int j=-2;j<=2;j++){
     int x=(int(floor(X+.5))+j+g.m)%g.m;
     double G=cell(x,g.g);norm+=G*G;
     for(int l=-1;l<=2;l++){
       int base=g.id(x,0,(w0+l+g.n)%g.n);
       double wt=G*cubic(l,W-w0);
       for(int r=0;r<5;r++){double q=u[base+r];dr+=wt*q*cos(TAU*r/5);di-=wt*q*sin(TAU*r/5);}
     }
   }
   dr/=norm;di/=norm;
   *obs={X,W,H,Z,E/H,Q/Z,atan2(ci,cr),hypot(ci,cr),atan2(di,dr),hypot(di,dr)/(2.5*fabs(eps))};
 }
}
struct Dist {double all,tag,coreAll,core,start,axial;};
__global__ void contrasts(Graph g,const double* u,const double* p,const double* v,const double* q,const Obs* a,const Obs*b,Dist*part){
 int k=blockIdx.x*256+threadIdx.x;
 double X=a->x+.5*remainder(b->x-a->x,double(g.m)),W=a->w+.5*remainder(b->w-a->w,double(g.n));
 double D=0,Z=0;bool inside=false,atstart=false,axial=false;
 if(k<g.m*g.h*g.n){
   int x=k%g.m,y=(k/g.m)%g.h,w=k/(g.m*g.h);
   if(x>g.m/2)x-=g.m;if(y>g.h/2)y-=g.h;if(w>g.n/2)w-=g.n;
   double dx=remainder(x-X,double(g.m)),dw=remainder(w-W,double(g.n));
   inside=dx*dx+dw*dw+y*y<=625.000000001;
   atstart=x*x+y*y+w*w<=625;
   axial=x*x+y*y+dw*dw<=625.000000001;
   double A=0,P=0,du[5],dt[5];
   for(int j=0;j<5;j++){
      int i=5*k+j;
      double e=0,d=u[i]-v[i],f=g.rhs(i,u,e),h=g.rhs(i,v,e),r=(2*d-2*(p[i]-q[i])+g.dt*g.dt*(f-h))/(2*g.dt);
      D+=d*d+r*r; A+=d; P+=r;du[j]=d;dt[j]=r;
   }
   for(int j=0;j<5;j++){double d=du[j]-A/5,h=dt[j]-P/5;Z+=d*d+h*h;}
 }
 Dist s;
 s.all=sum256(D);s.tag=sum256(Z);s.coreAll=sum256(inside?D:0);s.core=sum256(inside?Z:0);s.start=sum256(atstart?Z:0);s.axial=sum256(axial?Z:0);
 if(!threadIdx.x)part[blockIdx.x]=s;
}
__global__ void finish(const Dist* part,int nb,Dist*result){
 Dist s={};
 for(int j=threadIdx.x;j<nb;j+=256){
   Dist p=part[j];s.all+=p.all;s.tag+=p.tag;s.coreAll+=p.coreAll;s.core+=p.core;s.start+=p.start;s.axial+=p.axial;
 }
 s.all=sum256(s.all);s.tag=sum256(s.tag);s.coreAll=sum256(s.coreAll);s.core=sum256(s.core);s.start=sum256(s.start);s.axial=sum256(s.axial);
 if(!threadIdx.x)*result=s;
}
void run(int m,int h,int n,int T,int mode,int axis,double v,double eps,int div){
 double dt=1./div;Graph graph{m,h,n,mode,dt};
 int L=m*h*n,N=5*L,nb=(L+255)/256;
 double *u,*p,*ua[2],*pa[2];Moment*part;double2*weights;Obs*out;
 Dist *dots,*result;
 CHECK(cudaMalloc(&dots,sizeof(Dist)*nb));CHECK(cudaMalloc(&result,sizeof(Dist)*(T+1)));
 int count=v?2:1;
 CHECK(cudaMalloc(&weights,sizeof(double2)*L));
 CHECK(cudaMalloc(&part,sizeof(Moment)*nb));CHECK(cudaMalloc(&out,sizeof(Obs)*(T+1)*count));
 for(int sign=0;sign<count;sign++){
 CHECK(cudaMalloc(&u,8ULL*N));CHECK(cudaMalloc(&p,8ULL*N));ua[sign]=u;pa[sign]=p;

 double B=TAU/5,F=sqrt(1.3+.25*(mode==3?0:1.0335520108566278)),c2=1.01;
 double g=1/sqrt(1-v*v/c2),dx=axis==0?0:axis==1?1:sqrt(.5),dw=axis==1?0:axis==0?1:sqrt(.5);
 std::vector<double> temp(N),amp(2*(m+n)+1);
 for(int j=0;j<2;j++){
   double t=-j*dt;
   static std::map<std::tuple<double,double>,double> cache;
   int bound=axis==0?n/2:axis==1?m/2:(m+n)/2;
   for(int k=-bound;k<=bound;k++){
      double S=g*(t-v*(axis==2?sqrt(.5):1.)*.2*k/c2);
      auto id=std::make_tuple(v,S);
      auto i=cache.find(id);
      amp[k+m+n]=i==cache.end()?(cache[id]=osc(S)):i->second;
   }
   for(int w=0;w<n;w++)for(int y=0;y<h;y++)for(int x=0;x<m;x++){
     int X=x>m/2?x-m:x,Y=y>h/2?y-h:y,W=w>n/2?w-n:w;
     int key=axis==0?W:axis==1?X:X+W;
     double q=.2*(dx*X+dw*W),S=g*(t-v*q/c2),delta=g*(q-v*t)-q,U=.2*X+dx*delta,V=.2*W+dw*delta;
     double env=exp(-.05*(U*U+.04*Y*Y+V*V)/c2);double a=env*amp[key+m+n],d=(sign?-eps:eps)*env*cell(x,mode);
     for(int r=0;r<5;r++)temp[5*((w*h+y)*m+x)+r]=a+d*cos(B*r+F*S);
   }
   CHECK(cudaMemcpy(j?p:u,temp.data(),8ULL*N,cudaMemcpyHostToDevice));
 }
 }
 for(int t=0;t<=div*T;t++){
   if(t%div==0){
     for(int j=0;j<count;j++){
       moments<<<nb,256>>>(graph,ua[j],pa[j],weights,part);
       readout<<<1,256>>>(graph,ua[j],pa[j],weights,part,nb,out+t/div+j*(T+1),eps);
     }
     if(count==2){
       contrasts<<<nb,256>>>(graph,ua[0],pa[0],ua[1],pa[1],out+t/div,out+t/div+T+1,dots);
       finish<<<1,256>>>(dots,nb,result+t/div);
     }
   }
   if(t<div*T)for(int j=0;j<count;j++){
        update<<<(N+255)/256,256>>>(graph,ua[j],pa[j],N);std::swap(ua[j],pa[j]);
   }
 }
 CHECK(cudaGetLastError());
 std::vector<Obs> obs((T+1)*count);CHECK(cudaMemcpy(obs.data(),out,obs.size()*sizeof(Obs),cudaMemcpyDeviceToHost));
 std::vector<Dist> d(T+1);if(count==2)CHECK(cudaMemcpy(d.data(),result,d.size()*sizeof(Dist),cudaMemcpyDeviceToHost));
 CHECK(cudaFree(dots));CHECK(cudaFree(result));
 CHECK(cudaFree(weights));CHECK(cudaFree(part));CHECK(cudaFree(out));
 for(int j=0;j<count;j++){
    CHECK(cudaFree(ua[j]));CHECK(cudaFree(pa[j]));
    double X=0,W=0;
    for(int t=0;t<=T;t++){
       Obs o=obs[t+j*(T+1)];X+=remainder(o.x-X,m);W+=remainder(o.w-W,n);
       Dist c=d[t];
       printf("%d %d %d %d %d %.2f %.3f %d %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g\n",m,h,n,mode,axis,v,j?-eps:eps,t,.2*X,.2*W,o.energy,o.tag,o.coreE,o.coreZ,o.angleC,o.absC,o.angleD,o.absD,c.all,c.tag,c.coreAll,c.core,c.start,c.axial);
    }
 }
 fflush(stdout);fprintf(stderr,"done %d %d %d %.2f %.3f\n",m,mode,axis,v,eps);
}
int main(int argc,char**argv){
 int c;CHECK(cudaGetDeviceCount(&c));if(c!=1)return 2;
 cudaDeviceProp p;CHECK(cudaGetDeviceProperties(&p,0));fprintf(stderr,"CUDA device 0 %s\n",p.name);
 for(int i=1;i+8<argc;i+=9)run(atoi(argv[i]),atoi(argv[i+1]),atoi(argv[i+2]),atoi(argv[i+3]),atoi(argv[i+4]),atoi(argv[i+5]),atof(argv[i+6]),atof(argv[i+7]),atoi(argv[i+8]));
}
