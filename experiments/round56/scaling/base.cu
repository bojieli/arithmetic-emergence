#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
#define CK(expr) do{cudaError_t err=(expr);if(err!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(err));exit(1);}}while(0)
const int B=256;
__device__ double sumblock(double x){
 __shared__ double sh[B];int t=threadIdx.x;sh[t]=x;__syncthreads();
 for(int d=B/2;d;d/=2){if(t<d)sh[t]+=sh[t+d];__syncthreads();}
 return sh[0];
}
__host__ __device__ int start(int x){return x*(x+1)*(x+2)/6;}
__device__ int addr(int a,int b,int c){
 int x=max(a,max(b,c)),z=min(a,min(b,c)),y=a+b+c-x-z;
 return start(x)+y*(y+1)/2+z;
}
__device__ int fold(int x,int r){return x<0?-x:(x>r?2*r-x:x);}
struct Grid{int R,N;int *links;double *source,*vol;};
__global__ void prepare(Grid g,double sigma){
 int x=blockIdx.x,y=blockIdx.y;if(x<y)return;
 for(int z=threadIdx.x;z<=y;z+=blockDim.x){
  int j=addr(x,y,z),R=g.R;
  int mult=(x==z?1:(x==y||y==z?3:6))*(x&&x<R?2:1)*(y&&y<R?2:1)*(z&&z<R?2:1);
  g.vol[j]=.04*mult;
  double d=.04*(x*x+y*y+z*z);
  g.source[j]=d<=4.00001?exp(-.5*d/(sigma*sigma)):0.;
  for(int i=0;i<4;i++){
    int h=(i%2?1:-1)*(i<2?5:1);
    g.links[j+(3*i)*g.N]=addr(fold(x+h,R),y,z);
    g.links[j+(3*i+1)*g.N]=addr(x,fold(y+h,R),z);
    g.links[j+(3*i+2)*g.N]=addr(x,y,fold(z+h,R));
  }
 }
}
__device__ double lap(Grid g,const double *u,int j){
 double a=u[j],out=0.;
 #pragma unroll
 for(int c=0;c<2;c++){
  double s=0.;
  #pragma unroll
  for(int d=0;d<6;d++)s+=u[g.links[(d+c*6)*g.N+j]]-a;
  out+=(c?.25:1.)*s;
 }
 return out;
}
__global__ void init(int N,double *u,double *p,double bg){
 int j=blockIdx.x*B+threadIdx.x;if(j<N)u[j]=p[j]=bg;
}
__global__ void step(Grid g,double *u,double *p,double force,double *work){
 int j=blockIdx.x*B+threadIdx.x;
 double w=0;
 if(j<g.N){
  double a=u[j],l=lap(g,u,j),J=(j<286?force*g.source[j]:0.);
  double y=2*a-p[j]+.04*(l-a+(a?.2*a*log(fabs(a)):0.)+J);
  w=.5*(y-p[j])*J*g.vol[j];p[j]=y;
 }
 if(work && blockIdx.x<2){
    double total=sumblock(w);if(!threadIdx.x)work[blockIdx.x]=total;
 }
}
__device__ double V(double a){return a?.05*a*a*(1-2*log(fabs(a))):0.;}
__global__ void energy(Grid g,const double *u,const double *p,double *out){
 int j=blockIdx.x*B+threadIdx.x;
 double e=0;
 if(j<g.N){
   double a=u[j],b=p[j];
   e=.5*g.vol[j]*(25*(a-b)*(a-b)+a*(b-lap(g,p,j))+V(a)+V(b));
 }
 double block=sumblock(e);if(!threadIdx.x)out[blockIdx.x]=block;
}
__global__ void flux(double *u,double *p,double *out){
 int y=blockIdx.x,k=blockIdx.y,r=20*(k+1);
 if(y>r)return;
 double s=0;
 int x=threadIdx.x;
 if(x<=y){
   for(int d=0;d<2;d++){
     int h=d?1:5;
     for(int w=r-h+1;w<=r;w++){
        int i=addr(x,y,w),j=addr(x,y,w+h);
        s+=(d?.25:1.)*(p[i]*u[j]-u[i]*p[j]);
     }
   }
   s*=.5*.04*6*(x==y?1:2)*(x?2:1)*(y?2:1);
 }
 double block=sumblock(s);
 if(!x){out[k*162+y]=block;if(!y)out[k*162+161]=u[start(r)];}
}
struct Model{
 Grid g;
 int blocks,side;
 double *u,*p,*partial,*meas,*work;
 vector<double> tmp;
 Model(int L,double sigma):side(L){
   g.R=5*L/2;g.N=start(g.R+1);blocks=(g.N+B-1)/B;
   CK(cudaMalloc(&g.links,48ULL*g.N));CK(cudaMalloc(&g.source,8ULL*g.N));CK(cudaMalloc(&g.vol,8ULL*g.N));
   CK(cudaMalloc(&u,8ULL*g.N));CK(cudaMalloc(&p,8ULL*g.N));CK(cudaMalloc(&partial,blocks*8ULL));
   CK(cudaMalloc(&meas,701ULL*8*162*8));CK(cudaMalloc(&work,1400ULL*8));tmp.resize(blocks);
   prepare<<<dim3(g.R+1,g.R+1),128>>>(g,sigma);CK(cudaGetLastError());
 }
 ~Model(){for(auto q:{u,p,partial,meas,work,g.vol,g.source})CK(cudaFree(q));CK(cudaFree(g.links));}
 double E(){
   energy<<<blocks,B>>>(g,u,p,partial);CK(cudaMemcpy(tmp.data(),partial,blocks*8ULL,cudaMemcpyDeviceToHost));
   long double total=0;for(double x:tmp)total+=x;
   if(!isfinite((double)total))exit(5);return total;
 }
 double run(int freq,int phase,double a,double bg,int tag,double sigma,double target){
   init<<<blocks,B>>>(g.N,u,p,bg);bool store=tag>=0;
   int ticks=store?700:400;
   double e0=0,e1=0,e2=0,e3=0,e4=0;
   for(int t=0;t<=ticks;t++){
      if(store){
        flux<<<dim3(161,8),B>>>(u,p,meas+t*8*162);
        if(t==0)e0=E();if(t==200)e1=E();if(t==400)e2=E();if(t==500)e3=E();if(t==700)e4=E();
      }
      if(t==ticks)break;
      double ramp=t<50?pow(sin(M_PI*t/100.),2):1.;
      double f=t>=400?0.:a*ramp*sin(2*M_PI*freq*t/400+phase*M_PI/2.);
      step<<<blocks,B>>>(g,u,p,f,store?work+2*t:nullptr);swap(u,p);
   }
   if(!store)return E();
   vector<double> probe(701*8*162),wk(1400);
   CK(cudaMemcpy(probe.data(),meas,probe.size()*8,cudaMemcpyDeviceToHost));
   CK(cudaMemcpy(wk.data(),work,wk.size()*8,cudaMemcpyDeviceToHost));
   printf("CASE %d %d %d %d %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g\n",tag,side,freq,phase,a,bg,sigma,target,e0,e1,e2,e3,e4);
   for(int t=0;t<=700;t++){
      printf("%d %.17g",t,t<700?wk[2*t]+wk[2*t+1]:0.);
      for(int k=0;k<8;k++){
        double s=0;int j=(t*8+k)*162;
        for(int x=0;x<=20*(k+1);x++)s+=probe[j+x];
        printf(" %.17g %.17g",probe[j+161],s);
      }puts("");
   }
   fflush(stdout);fprintf(stderr,"case %d L%d freq%d phase%d amp %.6g E80 %.9g\n",tag,side,freq,phase,a,e2);
   return e2;
 }
 double calibrate(int freq,int ph,double target){
   double low=0,hi=.0001;
   auto e=[&](double a){return run(freq,ph,a,0.,-1,0.,target);};
   while(e(hi)<target){low=hi;hi*=2;if(hi>1.)exit(6);}
   for(int i=0;i<17;i++){
      double mid=.5*(low+hi);
      if(e(mid)<target)low=mid;else hi=mid;
   }
   return .5*(low+hi);
 }
};
__constant__ double v0[15],cc[15],ss[15],cs[3],sn[3];
constexpr int L=151, N=L*L*L, pad=L/2, l=L*L;
__global__ void startpacket(double2* v,double2 *z){
 int a=threadIdx.x+B*blockIdx.x,k=blockIdx.y,q=k%3;
 if(a>=41*41*41)return;
 int x=a%41-20,y=a/41%41-20,w=a/(41*41)-20;
 double r=.04*(x*x+y*y+w*w),A=r<=16.000001?v0[5*q+(x+20)%5]*exp(-r/4.5):0.;
 int i=k*N+x+pad+L*(y+pad)+l*(w+pad);
 v[i]=make_double2(A,0.);z[i]=make_double2(A*cs[q],-A*sn[q]);
}
__device__ double outer(double2 a,double2 b){return a.x*b.x+a.y*b.y;}
__device__ double grad(const double* u,int x,int y,int w){
 double a=u[addr(abs(x),abs(y),abs(w))];
 return .8-.2*log(fabs(a));
}
__global__ void packet(const double *u,const double2 *v,double2 *z,int radius,int t,double *part){
 int side=2*radius+1,a=threadIdx.x+B*blockIdx.x,k=blockIdx.y,q=k%3;
 double vals[7]={};
 if(a<side*side*side){
   int x=a%side-radius,y=a/side%side-radius,w=a/(side*side)-radius,d=40*(1+k/3);
   int j=k*N+(x+pad)+L*(y+pad)+l*(w+pad);
   double2 f=v[j],p=z[j];
   double s=grad(u,x,y,w+d);
   int ph=q*5+(x+100)%5;
   double re=0.,im=0.;
   if(t!=10){
     for(int g=0;g<2;g++){
       int h=g?1:5;
       double2 left=v[j-L*h],right=v[j+L*h];
       double c=g?cc[ph]:1.,st=g?ss[ph]:0.,scale=g?.25:1.;
       re+=scale*(v[j-h].x+v[j+h].x+c*(left.x+right.x)-st*(right.y-left.y)+v[j-l*h].x+v[j+l*h].x-6*f.x);
       im+=scale*(v[j-h].y+v[j+h].y+c*(left.y+right.y)+st*(right.x-left.x)+v[j-l*h].y+v[j+l*h].y-6*f.y);
     }
     z[j]=make_double2(2*f.x-p.x+.04*(re-s*f.x),2*f.y-p.y+.04*(im-s*f.y));
     vals[0]=.1*(s-grad(u,x,y,w+d+5))*outer(f,v[j+5*l]);
   }
   if(t==0||t==10){
      vals[1]=2.5*(outer(p,v[j+5*l])-outer(p,v[j-5*l]));
      vals[2]=5*(p.x*f.y-p.y*f.x);
      vals[3]=.2*w*vals[2];
      vals[4]=outer(f,f);
      if((x*x+y*y+w*w)<=400)vals[5]=vals[4];
      vals[6]=.5*(25*(outer(f,f)+outer(p,p)-2*outer(p,f))+s*outer(p,f)-p.x*re-p.y*im);
   }
 }
 int count=t==0||t==10?7:1;
 for(int j=0;j<count;j++){
    double x=sumblock(vals[j]);
    if(!threadIdx.x)part[(k*7+j)*gridDim.x+blockIdx.x]=x;
 }
}
__global__ void final(double *part,int blocks,double *out,int count){
 int j=blockIdx.x;
 double x=0.;if(j%7<count)for(int i=threadIdx.x;i<blocks;i+=B)x+=part[j*blocks+i];
 double s=sumblock(x);if(!threadIdx.x)out[j]=s;
}
void profile(){
 double c[15],s[15],V[15],ca[3],sa[3];
 for(int q=0;q<3;q++){
    double v[5]={1,1,1,1,1},val=0.;
    for(int i=0;i<5;i++){c[5*q+i]=cos(2*M_PI*q*i/5);s[5*q+i]=sin(2*M_PI*q*i/5);}
    for(int t=0;t<250;t++){
      double g[5];for(int i=0;i<5;i++)g[i]=v[(i+1)%5]+v[(i+4)%5]+(4+2*c[5*q+i])*v[i];
      val=8-g[0];for(int i=0;i<5;i++)v[i]=g[i]/g[0];
    }
    double phi=2*asin(.1*sqrt(1+.25*val));
    ca[q]=cos(phi);sa[q]=sin(phi);
    for(int i=0;i<5;i++)V[5*q+i]=v[i];
    fprintf(stderr,"q=%d lambda=%.15g\n",q,val);
 }
 CK(cudaMemcpyToSymbol(cc,c,sizeof c));CK(cudaMemcpyToSymbol(ss,s,sizeof s));CK(cudaMemcpyToSymbol(v0,V,sizeof V));CK(cudaMemcpyToSymbol(cs,ca,sizeof ca));CK(cudaMemcpyToSymbol(sn,sa,sizeof sa));
}
void observe(Model &m,int freq,double drive,double bg){
 init<<<m.blocks,B>>>(m.g.N,m.u,m.p,bg);
 double2 *v,*z;double *part,*out;
 CK(cudaMalloc(&v,12ULL*N*16));CK(cudaMalloc(&z,12ULL*N*16));
 CK(cudaMalloc(&part,84ULL*(N/B+1)*8));CK(cudaMalloc(&out,84ULL*11*40*8));
 int n=0;
 for(int t=0;t<=1200;t++){
    if((600<t&&t<=800)||(1000<t&&t<=1200)){
       int base=t<=800?600:1000;
       int j=(t-1-base)%10+1;
       int radius=min(70,20+5*(j+1)),side=radius*2+1,blocks=(side*side*side+B-1)/B;
       packet<<<dim3(blocks,12),B>>>(m.u,v,z,radius,j,part);
       final<<<84,B>>>(part,blocks,out+84*n++,j==10?7:1);swap(v,z);
    }
    if(((600<=t&&t<800)||(1000<=t&&t<1200))&&t%10==0){
       CK(cudaMemset(v,0,12ULL*N*16));CK(cudaMemset(z,0,12ULL*N*16));
       startpacket<<<dim3((41*41*41+B-1)/B,12),B>>>(v,z);
       int blocks=(51*51*51+B-1)/B;
       packet<<<dim3(blocks,12),B>>>(m.u,v,z,25,0,part);
       final<<<84,B>>>(part,blocks,out+84*n++,7);swap(v,z);
    }
    if(t==1200)break;
    double ramp=t<50?pow(sin(M_PI*t/100.),2):1.;
    step<<<m.blocks,B>>>(m.g,m.u,m.p,drive*ramp*sin(2*M_PI*freq*t/400),nullptr);swap(m.u,m.p);
 }
 if(n!=440)exit(9);
 vector<double> vals(84*n);CK(cudaGetLastError());CK(cudaMemcpy(vals.data(),out,84*n*8,cudaMemcpyDeviceToHost));
 for(int i=0;i<40;i++)for(int k=0;k<12;k++){
    printf("%d %.17g %.17g %d %d %d",freq,drive,bg,(i<20?120:160)+2*i,8*(1+k/3),k%3);
    for(int t=0;t<=10;t++)for(int j=0;j<(t==0||t==10?7:1);j++){
       double a=vals[84*(11*i+t)+k*7+j];if(!isfinite(a)){fprintf(stderr,"nonfinite %d %d %d %d\n",i,k,t,j);exit(5);}
       printf(" %.17g",a);
    }
    puts("");
 }
 fflush(stdout);fprintf(stderr,"done freq%d amp%.5g bg%g\n",freq,drive,bg);
 CK(cudaFree(v));CK(cudaFree(z));CK(cudaFree(out));CK(cudaFree(part));
}
int main(int argc,char**argv){
 int count;CK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 profile();Model m(200,.8);
 if(argc==1){
   observe(m,28,0.,.001);
   observe(m,28,.00345445556640625,0.);
   observe(m,28,-.00345445556640625,0.);
   observe(m,22,.00334688720703125,0.);
   observe(m,34,.0068522216796875002,0.);
 }else{
   observe(m,10,.1017380859375,0.);observe(m,16,.046189160156250006,0.);observe(m,40,.03439736328125001,0.);
   observe(m,28,.00345445556640625,.001);
   observe(m,28,-.00345445556640625,.001);
 }
}
