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

using namespace std;
__global__ void addpulse(Graph g,double* q,Center source,int a,int b,int phase,int tick,int R,double amplitude){
 int idx=blockIdx.x*256+threadIdx.x;if(idx>=g.m*g.h*g.n*5)return;
 int x=idx/5%g.m, y=idx/(5*g.m)%g.h,w=idx/(5*g.m*g.h), z=idx%5;
 double X=.2*remainder(x-source.x,double(g.m)),Y=.2*remainder(double(y),double(g.h)),Z=.2*remainder(w-source.w,double(g.n)),r=X*X+Y*Y+Z*Z;
 if(r>R*R+1e-9)return;
 int q0=int(round(source.x)); int angle=(tick==0?z-(b+q0)*y:a*(x-q0)+phase)%5;
 q[idx]+=amplitude*exp(-.05*r)*cos(TAU*angle/5);
}

__global__ void gather(Graph g,const double*q,double4*dest,int j){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=g.m*g.h*g.n)return;
 double A=0,B=0;
 for(int k=0;k<5;k++){
   A+=q[i*5+k]*cos(TAU*k/5);
   B+=q[i*5+k]*sin(TAU*k/5);
 }
 double c=.2*cos(TAU*j/5),s=-.2*sin(TAU*j/5);
 double4 z=(j?dest[i]:make_double4(0,0,0,0));
 dest[i]=make_double4(z.x+A*c,z.y+A*s,z.z+B*c,z.w+B*s);
}
struct Totals { double a[10]; };
__global__ void measure(Graph g,const double4*joint,const double4*solo,Totals*dest,Center now,Center start){
 int i=blockIdx.x*256+threadIdx.x;
 double p[10]={};
 if(i<g.m*g.h*g.n){
  double4 a=joint[i],b=solo[i];
  double re=a.x-b.x,im=a.y-b.y,r=a.z-b.z,s=a.w-b.w;
  double v=re*re+im*im,z=v+r*r+s*s;
  int x=i%g.m,y=i/g.m%g.h,w=i/(g.m*g.h);
  double Y=.2*remainder(double(y),double(g.h));
  p[0]=z;if(!y)p[4]=v;
  for(int k=0;k<3;k++){
    double D=.2*remainder(w-((1-k)*now.w+k*start.w),double(g.n)); double X=.2*remainder(x-((1-k)*now.x+k*start.x),double(g.m));
    if(X*X+Y*Y+D*D<=25){
     p[1+k]=z;
     if(!y){
      p[5+k]=v;
      if(k==0){p[8]=re;p[9]=im;}
     }
    }
  }
 }
 for(int j=0;j<10;j++){
   double z=sum256(p[j]);
   if(!threadIdx.x) atomicAdd(&dest->a[j],z);
 }
}

constexpr int width=51;
constexpr int size2=width*width;
__global__ void disk(Graph g,const double4*joint,const double4*solo,double2*dest,Center c){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=size2)return;
 int X=int(round(c.x))+i%width-25, W=int(round(c.w))+i/width-25;
 int x=(X+g.m)%g.m,w=(W+g.n)%g.n;
 double dx=.2*(X-c.x),dw=.2*(W-c.w);
 int j=w*g.m*g.h+x;
 dest[i]=dx*dx+dw*dw<=25 ? make_double2(joint[j].x-solo[j].x,joint[j].y-solo[j].y):make_double2(0,0);
}

struct Work{double e[8];};
__device__ double energy(Graph g,int i,double*u,double*p){
 double E,rhs=g.rhs(i,u,E);
 double v=(u[i]-p[i])/g.dt+.5*g.dt*rhs;
 return .5*(E+v*v);
}
__global__ void weights_local(Graph g,double*u,double*p,double*mask,int radius,int shift){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=g.m*g.h*g.n)return;
 if(!radius){mask[i]=0;return;}
 int k=(i+shift*g.m*g.h)%(g.m*g.h*g.n);
 double e=0;
 for(int l=0;l<5;l++)e+=.2*energy(g,5*k+l,u,p);
 double r=sqrt(fmax(0.,-10.1*log(fmax(e,1e-100)/.55)));
 mask[i]=r<=radius-1?1:r>=radius+1?0:.5+.5*cos(TAU*(r-radius+1)/4);
}
__global__ void intervene(Graph g,double*u,double*p,double*U,double*P,const double*mask,Work*cost){
 int i=blockIdx.x*256+threadIdx.x;
 double h=0,d=0;
 if(i<g.m*g.h*g.n*5){
  h=mask[i/5];
  double a=0,b=0;for(int j=i-i%5;j<i-i%5+5;j++){a+=u[j];b+=p[j];} a*=.2;b*=.2;
  U[i]=h==1?a:u[i]+h*(a-u[i]);P[i]=h==1?b:p[i]+h*(b-p[i]);
  d=(U[i]-u[i])*(U[i]-u[i])+(P[i]-p[i])*(P[i]-p[i]);
 }
 double w=sum256(h*.2),v=sum256(d);
 if(!threadIdx.x){atomicAdd(&cost->e[4],w);atomicAdd(&cost->e[5],v);}
}
__global__ void account(Graph g,double*u,double*p,double*U,double*P,Work*cost){
 int i=blockIdx.x*256+threadIdx.x;
 double x=0,y=0;
 if(i<g.m*g.h*g.n*5){x=energy(g,i,u,p);y=energy(g,i,U,P);}
 double a=sum256(x),b=sum256(y),d=sum256(y-x),s=sum256(fabs(y-x));
 if(!threadIdx.x){atomicAdd(&cost->e[0],a);atomicAdd(&cost->e[1],b);atomicAdd(&cost->e[2],d);atomicAdd(&cost->e[3],s);}
}

__global__ void outside(Graph g,double*u,double*p,double*U,double*P,const double*mask,Center c,int radius,Work*cost){
 int i=blockIdx.x*256+threadIdx.x;
 double h=0,d=0;
 if(i<g.m*g.h*g.n && mask[i]>0){
  double X=remainder(double(i%g.m)-c.x,double(g.m)),Y=remainder(double(i/g.m%g.h),double(g.h)),W=remainder(i/g.m/g.h-c.w,double(g.n));
  if(.2*sqrt(X*X+Y*Y+W*W)>radius+1){
   h=mask[i];for(int j=5*i;j<5*i+5;j++)d+=(U[j]-u[j])*(U[j]-u[j])+(P[j]-p[j])*(P[j]-p[j]);
  }
 }
 double a=sum256(h),b=sum256(d);
 if(!threadIdx.x){atomicAdd(&cost->e[6],a);atomicAdd(&cost->e[7],b);}
}
__global__ void audit(Graph g,const double*u,const double*U,const double*mask,unsigned long long*errs){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=g.m*g.h*g.n||mask[i]==0)return;
 double retain=1-mask[i];
 double x=0,y=0;
 for(int j=0;j<5;j++){x+=.2*u[5*i+j];y+=.2*U[5*i+j];}
 double err=0;
 for(int j=0;j<5;j++)err=fmax(err,fabs((U[5*i+j]-y)-retain*(u[5*i+j]-x)));
 atomicMax(&errs[0],(unsigned long long)__double_as_longlong(fabs(x-y)));
 atomicMax(&errs[1],(unsigned long long)__double_as_longlong(err));
}
int main(int argc,char**argv){
 int quick=atoi(argv[1]),axis=0,m=150,n=300,h=150,R=10,L=m*h*n,N=L*5,nb=(L+255)/256;
 int times[]={212,394,424,454,514};
 double dt=.2,v=atoi(argv[2])==27?.27:.35,c2=1.01,gamma=1/sqrt(1-v*v/c2);
 Graph g{m,h,n,0,dt,1};
 double *maskLocal;CHECK(cudaMalloc(&maskLocal,8ULL*L));double *u,*p,*U,*P,*oscbuf,*plane,*temp1,*temp2; unsigned long long*errs; CHECK(cudaMalloc(&errs,2*sizeof(unsigned long long)));CHECK(cudaMemset(errs,0,2*sizeof(unsigned long long))); Work *devCost; Work cost[5];CHECK(cudaMalloc(&devCost,sizeof(cost)));
 Moment*part;double2*weights;Center*centers;
 for(double** f:{&u,&p,&U,&P,&temp1,&temp2})CHECK(cudaMalloc(f,8ULL*N));
 CHECK(cudaMalloc(&part,sizeof(Moment)*nb));CHECK(cudaMalloc(&weights,sizeof(double2)*L));
 CHECK(cudaMalloc(&centers,sizeof(Center)*10));CHECK(cudaMalloc(&plane,8ULL*m*n*8));
 vector<double> amp(2*(m+n)+1);CHECK(cudaMalloc(&oscbuf,8*amp.size()));
 for(int j=0;j<2;j++){
  for(int k=-(m+n)/2;k<=(m+n)/2;k++)amp[k+m+n]=osc(gamma*(-j*.2-v*.2*k*(axis==2?sqrt(.5):1.)/c2));
  CHECK(cudaMemcpy(oscbuf,amp.data(),8*amp.size(),cudaMemcpyHostToDevice));
  init<<<nb,256>>>(g,oscbuf,j?p:u,axis,v,0,-j*.2);
 }
 int pos=0;
 for(int t=-300;t<=514;t++){
  if(t==0){CHECK(cudaMemcpy(U,u,N*8ULL,cudaMemcpyDeviceToDevice));CHECK(cudaMemcpy(P,p,N*8ULL,cudaMemcpyDeviceToDevice));}

  if(t==0||(pos>0&&pos<=5&&times[pos-1]==t)){
   moments<<<nb,256>>>(g,u,p,weights,part,0);reduce_center<<<1,256>>>(g,part,nb,centers+pos);pos++;
  }
  update<<<(N+255)/256,256>>>(g,u,p,N);swap(u,p);
 }
 Center cen[10];CHECK(cudaMemcpy(cen,centers,sizeof(cen),cudaMemcpyDeviceToHost));


 double2 *dev;CHECK(cudaMalloc(&dev,5ULL*size2*sizeof(double2)));vector<double2> host(5*size2);
 double4 *records,*zero;Totals *gpu;
 CHECK(cudaMalloc(&records,5ULL*L*sizeof(double4)));CHECK(cudaMalloc(&zero,L*sizeof(double4)));
 CHECK(cudaMemset(zero,0,L*sizeof(double4)));CHECK(cudaMalloc(&gpu,5*sizeof(Totals)));
 for(int blank=0;blank<2;blank++)for(int a=1;a<5;a++)for(int mode=0;mode<15;mode++){
  if(quick&&mode!=0&&mode!=5)continue;
  bool old=mode!=5&&mode!=11,newwrite=mode<12;
  int b2=mode<6?4:2,a2=a;
  int mask=mode>=12?mode-12:mode%6;
  int rad=mask==1||mask==3?5:mask==2||mask==4?10:0;
  int shift=mask==3||mask==4?125:0;
  CHECK(cudaMemset(devCost,0,sizeof(cost)));
  for(int phase=0;phase<5;phase++){
   if(blank){CHECK(cudaMemset(u,0,N*8ULL));CHECK(cudaMemset(p,0,N*8ULL));}
   else{CHECK(cudaMemcpy(u,U,N*8ULL,cudaMemcpyDeviceToDevice));CHECK(cudaMemcpy(p,P,N*8ULL,cudaMemcpyDeviceToDevice));}
   pos=0;
   for(int t=0;t<=514;t++){
    if(t==times[pos]){gather<<<nb,256>>>(g,u,records+pos*L,phase);pos++;}
    if(old&&(t==0||t==2))addpulse<<<(N+255)/256,256>>>(g,u,cen[0],a,1,phase,t,R,.01);
    if(t==212){
     weights_local<<<nb,256>>>(g,u,p,maskLocal,rad,shift);
     intervene<<<(N+255)/256,256>>>(g,u,p,temp1,temp2,maskLocal,devCost+phase);
     outside<<<nb,256>>>(g,u,p,temp1,temp2,maskLocal,cen[1],rad,devCost+phase);
     account<<<(N+255)/256,256>>>(g,u,p,temp1,temp2,devCost+phase);
     if(rad){
      audit<<<nb,256>>>(g,u,temp1,maskLocal,errs);
      audit<<<nb,256>>>(g,p,temp2,maskLocal,errs);
     }
     swap(u,temp1);swap(p,temp2);
    }
    if(newwrite&&(t==212||t==214))addpulse<<<(N+255)/256,256>>>(g,u,cen[1],a2,b2,phase,t-212,R,.01);
    if(t<514){update<<<(N+255)/256,256>>>(g,u,p,N);swap(u,p);}
   }
  }
  for(int k=0;k<5;k++)disk<<<(size2+255)/256,256>>>(g,records+k*L,zero,dev+k*size2,cen[k+1]);
  CHECK(cudaMemcpy(host.data(),dev,5*size2*sizeof(double2),cudaMemcpyDeviceToHost));
  CHECK(cudaMemcpy(cost,devCost,sizeof(cost),cudaMemcpyDeviceToHost));Totals sums[5];CHECK(cudaMemset(gpu,0,sizeof(sums)));
  for(int k=0;k<5;k++)measure<<<nb,256>>>(g,records+k*L,zero,gpu+k,cen[k+1],cen[k==0?0:1]);
  CHECK(cudaMemcpy(sums,gpu,sizeof(sums),cudaMemcpyDeviceToHost));
  for(int k=0;k<5;k++){
   printf("%d %d %d %d %.17g %.17g %.17g %.17g",blank,a,mode,times[k],cen[0].w,cen[1].w,cen[k+1].x,cen[k+1].w);
   for(double z:sums[k].a)printf(" %.17g",z);
   for(auto r:cost)for(double z:r.e)printf(" %.17g",z);
   puts("");if(fwrite(host.data()+k*size2,sizeof(double2),size2,stdout)!=size2)return 2;
  }
  fflush(stdout);
 }
 double diagnostics[2];CHECK(cudaMemcpy(diagnostics,errs,sizeof(diagnostics),cudaMemcpyDeviceToHost));
 fprintf(stderr,"max mean and centered residue error %.17g %.17g\n",diagnostics[0],diagnostics[1]);
 if(!(diagnostics[0]<1e-10&&diagnostics[1]<1e-10))return 4;
}
