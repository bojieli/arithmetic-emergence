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
__device__ double cubic(int i,double u){
 double a=1;for(int k=-1;k<=2;k++)if(i!=k)a*=(u-k)/(i-k);return a;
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
__global__ void extract(Graph g,const double*u,double2*d){
 int k=blockIdx.x*256+threadIdx.x;if(k>=g.m*g.h*g.n)return;
 double a=0,b=0;
 for(int j=0;j<5;j++){
   double q=u[5*k+j];
   a+=q*cos(TAU*j/5);b-=q*sin(TAU*j/5);
 }
 d[k]=make_double2(.4*a,.4*b);
}
__global__ void apply(Graph g,const double*base,const double2*tag,double*plus,double*minus,
                      const Center*ctr,int radius,int shift,double phase,int blank){
 int k=blockIdx.x*256+threadIdx.x;if(k>=g.m*g.h*g.n)return;
 int x=k%g.m,y=k/g.m%g.h,w=k/(g.m*g.h),j=(y+g.h-shift)%g.h;
 double dx=remainder(x-ctr->x,double(g.m)),dy=remainder(double(j),double(g.h)),dw=remainder(w-ctr->w,double(g.n));
 double2 mode=tag[g.id(x,j,w)/5];
 bool inside=dx*dx+dy*dy+dw*dw<=25.*radius*radius+1e-10;
 for(int i=0;i<5;i++){
    double c=(blank?0:base[k*5+i]),a=TAU*i/5+phase;
    double d=inside?.5*(mode.x*cos(a)-mode.y*sin(a)):0;
    plus[k*5+i]=c+d;minus[k*5+i]=c-d;
 }
}
__global__ void readtag(Graph g,const double*u,const Center*cen,double2*out){
 double X=cen->x,W=cen->w,a=0,b=0,norm=0;int w0=floor(W);
 for(int j=-2;j<=2;j++){
   int x=(int(floor(X+.5))+j+g.m)%g.m;
   double G=cell(x,0);norm+=G*G;
   for(int l=-1;l<=2;l++){
     int base=g.id(x,0,(w0+l+g.n)%g.n);
     double wt=G*cubic(l,W-w0);
     for(int r=0;r<5;r++){double q=u[base+r];a+=wt*q*cos(TAU*r/5);b-=wt*q*sin(TAU*r/5);}
   }
 }
 *out=make_double2(.4*a/norm,.4*b/norm);
}
struct Reading{double values[8];};
__global__ void power(Graph g,const double*u,const double*p,const double*v,const double*q,
                      const Center*c,const Center*initial,Reading*out){
 int k=blockIdx.x*256+threadIdx.x;
 double neutral=0,tag=0;
 bool inside[4]={true,false,false,false};
 if(k<g.m*g.h*g.n){
    int x=k%g.m,y=k/g.m%g.h,w=k/(g.m*g.h);if(y>g.h/2)y-=g.h;
    for(int j=0;j<3;j++){
       double X=(1-j)*c->x+j*initial->x,W=(1-j)*c->w+j*initial->w;
       double dx=remainder(x-X,double(g.m)),dw=remainder(w-W,double(g.n));
       inside[j+1]=dx*dx+dw*dw+y*y<=625.000000001;
    }
    double A=0,P=0,du[5],dt[5];
    for(int j=0;j<5;j++){
       int i=5*k+j;
       double e=0,d=u[i]-v[i],f=g.rhs(i,u,e),F=g.rhs(i,v,e),s=(2*d-2*(p[i]-q[i])+g.dt*g.dt*(f-F))/(2*g.dt);
       A+=d;P+=s;du[j]=d;dt[j]=s;
    }
    neutral=(A*A+P*P)/5;
    for(int j=0;j<5;j++){double d=du[j]-A/5,s=dt[j]-P/5;tag+=d*d+s*s;}
 }
 for(int j=0;j<4;j++){
    double u1=sum256(inside[j]?tag:0);
    double u2=sum256(inside[j]?neutral:0);
    if(threadIdx.x==0){atomicAdd(&out->values[2*j],u1);atomicAdd(&out->values[2*j+1],u2);}
 }
}

__global__ void rescale(double*u,double*p,int n,double factor){
 int i=blockIdx.x*256+threadIdx.x;
 if(i<n){u[i]*=factor;p[i]*=factor;}
}
__global__ void totalE(const Moment* part,int nb,double*e){
 double v=0;
 for(int i=threadIdx.x;i<nb;i+=256)v+=part[i].e;
 double t=sum256(v);
 if(!threadIdx.x)*e=t;
}
int main(int argc,char**argv){
 int count;CHECK(cudaGetDeviceCount(&count));if(count!=1||argc!=3)return 2;
 int axis=atoi(argv[1]),extended=atoi(argv[2]);
 int m=extended?500:300,n=m,h=extended?150:120,T=extended?600:300;
 int L=m*h*n,N=5*L,nb=(L+255)/256,frames=T/60+1;
 double dt=.2,v=.35,micro=.2,c2=1.01,gamma=1/sqrt(1-v*v/c2);
 Graph graph{m,h,n,0,dt,1};
 size_t freeB,totalB;CHECK(cudaMemGetInfo(&freeB,&totalB));
 size_t demand=48ULL*N+3*sizeof(double2)*L+sizeof(Moment)*nb+1024ULL*1024*1024;
 if(demand>freeB)return 3;
 double *ua[2],*pa[2],*oscbuf,*U,*P; Moment*part;double2*weights,*mode,*before,*ref,*reads;Reading*out;Center*centers;
 CHECK(cudaMalloc(&weights,sizeof(double2)*L));CHECK(cudaMalloc(&part,sizeof(Moment)*nb));
 CHECK(cudaMalloc(&mode,sizeof(double2)*L));CHECK(cudaMalloc(&before,sizeof(double2)*L));
 CHECK(cudaMalloc(&ref,sizeof(double2)*frames));CHECK(cudaMalloc(&reads,sizeof(double2)*frames*2));
 CHECK(cudaMalloc(&U,8ULL*N));CHECK(cudaMalloc(&P,8ULL*N));
 CHECK(cudaMalloc(&out,sizeof(Reading)*frames));CHECK(cudaMalloc(&centers,sizeof(Center)*frames));
 for(int j=0;j<2;j++){CHECK(cudaMalloc(&ua[j],8ULL*N));CHECK(cudaMalloc(&pa[j],8ULL*N));}
 std::vector<double>amp(2*(m+n)+1);CHECK(cudaMalloc(&oscbuf,8*amp.size()));
 for(int j=0;j<2;j++){
   double t=-dt*j;
   int bound=axis==0?n/2:axis==1?m/2:(m+n)/2;
   for(int k=-bound;k<=bound;k++)amp[k+m+n]=osc(gamma*(t-v*(axis==2?sqrt(.5):1.)*micro*k/c2));
   CHECK(cudaMemcpy(oscbuf,amp.data(),8*amp.size(),cudaMemcpyHostToDevice));
   for(int i=0;i<2;i++)init<<<nb,256>>>(graph,oscbuf,j?pa[i]:ua[i],axis,v,i?.004:0,t);
 }
 for(int t=-300;t<=T;t++){
   if(t==0){
      CHECK(cudaMemcpy(U,ua[0],8ULL*N,cudaMemcpyDeviceToDevice));CHECK(cudaMemcpy(P,pa[0],8ULL*N,cudaMemcpyDeviceToDevice));
      extract<<<nb,256>>>(graph,ua[1],mode);extract<<<nb,256>>>(graph,pa[1],before);
   }
   if(t>=0&&t%60==0){
      int j=t/60;
      moments<<<nb,256>>>(graph,ua[0],pa[0],weights,part,0);
      reduce_center<<<1,256>>>(graph,part,nb,centers+j);
      readtag<<<1,1>>>(graph,ua[1],centers+j,ref+j);
   }
   if(t<T)for(int j=0;j<2;j++){
      update<<<(N+255)/256,256>>>(graph,ua[j],pa[j],N);std::swap(ua[j],pa[j]);
   }
 }
 std::vector<Center> cen(frames);std::vector<double2> cal(frames),meas(2*frames);
 std::vector<Reading> data(frames);
 CHECK(cudaMemcpy(cen.data(),centers,sizeof(Center)*frames,cudaMemcpyDeviceToHost));
 CHECK(cudaMemcpy(cal.data(),ref,sizeof(double2)*frames,cudaMemcpyDeviceToHost));
 double *en; CHECK(cudaMalloc(&en,sizeof(double)));
 auto energy=[&](double*u,double*p){
  moments<<<nb,256>>>(graph,u,p,weights,part,0);
  totalE<<<1,256>>>(part,nb,en);
  double val;CHECK(cudaMemcpy(&val,en,8,cudaMemcpyDeviceToHost));return val;
 };
 double background=energy(U,P),target[2]={};
 for(int probe=0;probe<2;probe++)for(int blank=0;blank<2;blank++){
   int R=probe==0?4:8;
   int shift=0,zero=0;
   double phase=0;
   apply<<<nb,256>>>(graph,U,mode,ua[0],ua[1],centers,R,shift,phase,blank);
   apply<<<nb,256>>>(graph,P,zero?mode:before,pa[0],pa[1],centers,R,shift,phase,blank);
   for(int sign=0;sign<2;sign++){
    double *u=ua[sign], *p=pa[sign];
    double raw=energy(u,p),factor=1.,work=raw-(blank?0:background),lower=0,upper=0;
    if(!blank) target[sign]=work;
    else {
     for(int it=0;it<14;it++){
       double a=sqrt(target[sign]/work);
       if(fabs(a-1)<1e-10)break;
       rescale<<<nb*5,256>>>(u,p,N,a);factor*=a;
       work=energy(u,p);
     }
     rescale<<<nb*5,256>>>(u,p,N,.999);lower=energy(u,p);
     rescale<<<nb*5,256>>>(u,p,N,1.001/.999);upper=energy(u,p);
     rescale<<<nb*5,256>>>(u,p,N,1./1.001);work=energy(u,p);
     if(!(lower<work && work<upper && fabs(work/target[sign]-1)<1e-7))return 5;
    }
    printf("E %d %d %d %d %d %.17g %.17g %.17g %.17g %.17g %.17g %.17g\n",axis,extended,probe,blank,sign,background,raw,target[sign],factor,work,lower,upper);
   }
   CHECK(cudaMemset(out,0,sizeof(Reading)*frames));
   for(int t=0;t<=T;t++){
       if(t%60==0){
          int j=t/60;
          for(int i=0;i<2;i++)readtag<<<1,1>>>(graph,ua[i],centers+j,reads+2*j+i);
          power<<<nb,256>>>(graph,ua[0],pa[0],ua[1],pa[1],centers+j,centers,out+j);
       }
       if(t<T)for(int j=0;j<2;j++){
          update<<<(N+255)/256,256>>>(graph,ua[j],pa[j],N);std::swap(ua[j],pa[j]);
       }
   }
   CHECK(cudaGetLastError());
   CHECK(cudaMemcpy(data.data(),out,sizeof(Reading)*frames,cudaMemcpyDeviceToHost));
   CHECK(cudaMemcpy(meas.data(),reads,sizeof(double2)*2*frames,cudaMemcpyDeviceToHost));
   double x=0,w=0;
   for(int j=0;j<frames;j++){
     x+=remainder(cen[j].x-x,m);w+=remainder(cen[j].w-w,n);
     printf("%d %d %d %d %d %d %d %.17g %d %.17g %.17g %.17g %.17g",axis,extended,probe,blank,R,shift,zero,phase,j*12,.2*x,.2*w,cal[j].x,cal[j].y);
     for(int s=0;s<2;s++)printf(" %.17g %.17g",meas[2*j+s].x,meas[2*j+s].y);
     for(double val:data[j].values)printf(" %.17g",val);
     puts("");
   }
   fflush(stdout);fprintf(stderr,"done axis%d extended%d probe%d blank%d\n",axis,extended,probe,blank);
 }
}
