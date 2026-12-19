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
constexpr double pi=TAU/2;
double f(double x){return x*(.1*log(max(1e-100,x*x))-1.1);}
double osc1(double t){
 int n=int(abs(t)*256)+1;
 double x=1,v=0,h=t/n;
 while(n--){double a=f(x),b=f(x+h*v/2),c=f(x+h*v/2+h*h*a/4),d=f(x+h*v+h*h*b/2);
 x+=h*v+h*h*(a+b+c)/6;v+=h*(a+2*b+2*c+d)/6;}
 return x;
}

__device__ double mask(int x,int y,int m,int L){
 int mode=L/100; L%=100;
 int d=max((mode&2)?min(x,m-x):0,(mode&1)?min(y,m-y):0)-L;
 return d<=0?1:d>=10?0:.5+.5*cos(pi*d/10);
}
__global__ void seed(Graph g,double* u,double* p,const double* a,const double* b,int L){
 int i=blockIdx.x*256+threadIdx.x;if(i>=5*g.m*g.h*g.n)return;
 int x=i/5%g.m,y=i/(5*g.m)%g.h,w=i/(5*g.m*g.h);
 double d=mask(x,y,g.m,L);u[i]=a[w]*d;p[i]=b[w]*d;
}
__global__ void writepulse(Graph g,double*q,int L,double center,int a,int b,int t,int naive){
 int i=blockIdx.x*256+threadIdx.x;if(i>=5*g.m*g.h*g.n)return;
 int x=i/5%g.m,y=i/(5*g.m)%g.h,w=i/(5*g.m*g.h),z=i%5;
 double d=.2*remainder(w-center,double(g.n));if(fabs(d)>4)return;
 q[i]+=.01*mask(x,y,g.m,L)*exp(-.05*d*d)*cos(t==0?TAU*(((naive?0:x*y)-z+5*g.m-b*x)%5)/5:TAU*((a*y*5+x)%25)/25);
}
__global__ void sample(Graph g,double*q,double2*out){
 int w=blockIdx.x*256+threadIdx.x;if(w>=g.n)return;
 double r=0,i=0;
 for(int j=-2;j<=2;j++){
  double v=0;
  for(int x=-2;x<=2;x++)for(int z=0;z<5;z++)v+=cos(TAU*z/5)*q[g.id((g.m+5*j)%g.m,(g.h+x)%g.h,w)+z];
  r+=.2*cos(TAU*j/5)*v;i-=.2*sin(TAU*j/5)*v;
 }
 out[w]=make_double2(r,i);
}
int main(){
 int N=6250;

 vector<double> u(N),p(N),q(N);double v=.35,g=1/sqrt(1-v*v/1.01);
 for(int i=0;i<N;i++)for(int j=0;j<2;j++){double w=.2*remainder(i,N),t=-.2*j;
 (j?p:u)[i]=osc1(g*(t-v*w/1.01))*exp(-.05*pow(g*(w-v*t),2)/1.01);}
 vector<double> P,U,center;
 for(int t=-300;t<=62;t++){
  if(!t){P=p;U=u;}
  double re=0,im=0;
  for(int i=0;i<N;i++){
   double a=u[i],b=u[(i+1)%N],d=u[(i+5)%N];
   q[i]=1.86*a-p[i]+.01*(b+u[(i+N-1)%N])+.04*(d+u[(i+N-5)%N])+.004*a*log(max(a*a,1e-100));
   double e=pow((q[i]-p[i])/.4,2)+.25*pow(b-a,2)+pow(d-a,2)+a*a*(1.1-.1*log(max(1e-100,a*a)));
   re+=cos(2*pi*i/N)*e;im+=sin(2*pi*i/N)*e;
  }
  if(t>=0)center.push_back(.2*N*atan2(im,re)/(2*pi));p.swap(u);u.swap(q);
 }

 for(int m:{150}){ int n=300,K=m*m*n*5,nb=(K+255)/256;
 Graph G{m,m,n,0,.2,1};
 double *d1,*d2,*da,*db;double2*o;
 CHECK(cudaMalloc(&d1,K*8));CHECK(cudaMalloc(&d2,K*8));CHECK(cudaMalloc(&da,n*8));CHECK(cudaMalloc(&db,n*8));CHECK(cudaMalloc(&o,n*16));
 int c=round(center[0]*5);vector<double>A(n),B(n);vector<double2> H(n);
 for(int j=0;j<n;j++){int l=(c+N+(j<n/2?j:j-n))%N;A[j]=U[l];B[j]=P[l];}
 CHECK(cudaMemcpy(da,A.data(),8*n,cudaMemcpyHostToDevice));CHECK(cudaMemcpy(db,B.data(),8*n,cudaMemcpyHostToDevice));
 vector<double2> base(n*12);
 for(int mode=0;mode<16;mode++)for(int b=0;b<5;b++)for(int a=-1;a<5;a++){
  int L=(mode%4)*100+((mode&4)?25:50);

  seed<<<nb,256>>>(G,d1,d2,da,db,L);
  int times[]={3,4,5,6,8,10,14,20,26,38,50,62},pos=0;
  for(int t=0;t<=62;t++){
   if(t==0||(t==2&&a>=0))writepulse<<<nb,256>>>(G,d1,L,5*center[0]-c,a,b,t,mode>=8);
   if(t==times[pos]){
    pos++;sample<<<2,256>>>(G,d1,o);CHECK(cudaMemcpy(H.data(),o,n*16,cudaMemcpyDeviceToHost));
    if(a<0)copy(H.begin(),H.end(),base.begin()+(pos-1)*n);
    for(int paired=0;paired<2;paired++){
    double r=0,i=0,d=0;
    for(int j=0;j<n;j++)if(abs(remainder(j-5*center[t]+c,double(n)))<=25){
      auto h=base[(pos-1)*n+j];double x=H[j].x-paired*h.x,y=H[j].y-paired*h.y;r+=x*x-y*y;i+=2*x*y;d+=x*x+y*y;
    }
    printf("%d %d %d %d %d %.17g %.17g %.17g\n",mode+8*(m==300),paired,a,b,t-2,r,i,d);}
   }
   if(t<62){update<<<nb,256>>>(G,d1,d2,K);swap(d1,d2);}
  }
  fflush(stdout);
 }
 CHECK(cudaFree(d1));CHECK(cudaFree(d2));CHECK(cudaFree(da));CHECK(cudaFree(db));CHECK(cudaFree(o));
 }
}
