#include <complex>
#include <fstream>
#include <cuda_runtime.h>
#include <cstdio>
#include <iostream>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
#define OK(x) do{auto _e=(x); if(_e!=cudaSuccess){fprintf(stderr,"%s line %d\n",cudaGetErrorString(_e),__LINE__);exit(2);}}while(0)
constexpr double K=.20890894205034952,C=12*(1+K),pi=3.14159265358979323846,chi=.30901699437494745;
using Z=double2;
__device__ __forceinline__ Z operator+(Z a,Z b){return {a.x+b.x,a.y+b.y};}
__device__ __forceinline__ Z operator-(Z a,Z b){return {a.x-b.x,a.y-b.y};}
__device__ __forceinline__ Z operator*(double a,Z b){return {a*b.x,a*b.y};}
__device__ __forceinline__ Z operator*(Z a,Z b){return {a.x*b.x-a.y*b.y,a.y*b.x+a.x*b.y};}
__device__ __forceinline__ Z bar(Z a){return {a.x,-a.y};}
__device__ __forceinline__ double norm2(Z a){return a.x*a.x+a.y*a.y;}
__device__ __forceinline__ Z tw(int x){
 constexpr double a=.30901699437494745,b=.9510565162951535,c=-.8090169943749475,d=.5877852522924731;
 return {x==0?1.:x==1||x==4?a:c,x==0?0.:x==1?b:x==4?-b:x==2?d:-d};
}
struct Config{int m,n,N,d;double g,h,e,k,H,alpha;};
struct Vertex{
 int a,b,c;
 __device__ Vertex(int i,Config r){b=i%r.m;c=(i/r.m)%r.m;a=i/(r.m*r.m);}
 __device__ int off(int d,int j,Config r)const{
   int p=d==0?a:d==1?b:c,n=d==0?r.n:r.m;
   int delta=p+j>=n?j-n:p+j<0?j+n:j;
   return d==0?delta*(r.m*r.m):d==1?delta:delta*r.m;
 }
};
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
 Z x=u[i],v=x-r.h*p[i]+.02*force<false,false>(r,i,u,nullptr,nullptr);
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
__device__ double reduce(double a,bool peak){
 __shared__ double s[8];int j=threadIdx.x;
 for(int k=16;k;k/=2){double v=__shfl_down_sync(0xffffffff,a,k);a=peak?fmax(a,v):a+v;}
 if(!(j%32))s[j/32]=a;
 __syncthreads();
 double b=j<8?s[j]:0.;
 if(j<32)for(int k=16;k;k/=2){double v=__shfl_down_sync(0xffffffff,b,k);b=peak?fmax(b,v):b+v;}
 __syncthreads();return b;
}
struct Data{double I,Q,P;Z u,p;};
__device__ __forceinline__ Data obs(Config r,int i,const Z*u,const Z*p,const Z*S,double g,double gp){
 Z f=force<true,false>(r,i,u,S,nullptr);
 Z U=(1./g)*u[i],V=(1./r.h)*(gp*u[i]-g*p[i])+(.5*r.h*g/(r.e*r.e))*f;
 return Data{norm2(U),-(bar(U)*V).y,norm2(V),U,V};
}
__global__ void profile(Config r,const Z*u,const Z*p,const double*q,const Z*S,Row*part,double g,double gp){
 int a=blockIdx.y,tile=blockIdx.x*8+threadIdx.x/32,lane=threadIdx.x%32,n=r.m/5;
 int x=tile%n*5+lane%5-2,y=tile/n*5+lane/5-2;
 Row row={};Z sumU={},sumP={};
 if(tile<n*n&&lane<25){
   int i=(a*r.m+(y+r.m)%r.m)*r.m+(x+r.m)%r.m;
   auto w=obs(r,i,u,p,S,g,gp);
   row.y[0]=w.I;row.y[1]=w.Q;row.y[2]=w.P;row.y[3]=fmax(0.,-w.Q);
   row.y[4]=q[i];row.y[5]=q[i]*q[i];
   row.y[7]=(bar(u[i])*p[i]).y/r.h;
   row.y[8]=fabs(q[i])+sqrt(norm2(u[i]));row.y[9]=fabs(q[i]);
   double a0=y%5?chi:1.;
   sumU=a0*w.u;sumP=a0*w.p;
 }
 for(int k=16;k;k/=2){
   sumU.x+=__shfl_down_sync(0xffffffff,sumU.x,k);
   sumU.y+=__shfl_down_sync(0xffffffff,sumU.y,k);
   sumP.x+=__shfl_down_sync(0xffffffff,sumP.x,k);
   sumP.y+=__shfl_down_sync(0xffffffff,sumP.y,k);
 }
 if(!lane)row.y[6]=-(bar(sumU)*sumP).y/(5*(1+4*chi*chi));
 #pragma unroll 1
 for(int k=0;k<F;k++){
   double v=reduce(row.y[k],k>=F-2);
   if(threadIdx.x==0)part[a*gridDim.x+blockIdx.x].y[k]=v;
 }
}
__global__ void ball(Config r,const Z*u,const Z*p,const Z*S,Row*part,double g,double gp,int4 centers,int cp){
 int a=blockIdx.y,j=blockIdx.x*256+threadIdx.x;
 int radius=20*r.d,side=2*radius+1,m=r.m;
 Row row={};
 int x=j%side-radius,y=j/side%side-radius,w=j/(side*side)-radius;
 if(x*x+y*y+w*w<=radius*radius){
   int mid=cp<0?(a+cp+m)%m:a==0?centers.x:a==1?centers.y:a==2?centers.z:a==3?centers.w:cp;
   int u0=cp<0?centers.x:0,v0=cp<0?centers.y:0,c0=cp<0?centers.z:0;
   int i=((w+mid+c0+m)%m*m+(y+v0+m)%m)*m+(x+u0+m)%m;
   auto z=obs(r,i,u,p,S,g,gp);
   row.y[0]=z.I;row.y[1]=z.Q;row.y[2]=z.P;row.y[3]=fmax(0.,-z.Q);
 }
 for(int k=0;k<F;k++){
   double v=reduce(row.y[k],false);
   if(threadIdx.x==0)part[a*gridDim.x+blockIdx.x].y[k]=v;
 }
}

// Relative sensor offsets for the scoring apparatus. No detector sees these labels.
const int offsets[][3]={{0,0,0},{1,0,0},{0,1,0},{0,2,0},{-1,-1,0},{0,0,15},
                        {10,0,-15},{7,-6,15},{-16,12,0}};
constexpr int NCH=8;
__device__ inline Z phase2(int k){return tw((2*k%5+5)%5);}

// One block per relative transverse site. All axial positions use the same prefix.
__global__ __launch_bounds__(1024) void prefix(Config r,const Z*u,const Z*p,const Z*S,Z*partial,double g,double gp,int ax,int ay,int az){
 __shared__ Z buf[1024];
 int rad=20*r.d,D=2*rad+1,idx=blockIdx.x;
 int x=idx%D-rad,y=idx/D-rad,w=threadIdx.x,m=r.m;
 int d2=rad*rad-x*x-y*y;
 if(d2<0){if(w<D)partial[w*D*D+idx]=Z{};return;}
 int edge=(int)sqrt((double)d2);
 int len=D+2*edge;
 Z value{};
 if(w<len){
    int z=w-rad-edge;
    int i=(((z+az+m)%m)*m+(y+ay+m)%m)*m+(x+ax+m)%m;
    auto sample=obs(r,i,u,p,S,g,gp);value=Z{sample.I,sample.Q};
 }
 buf[w]=value;__syncthreads();
 for(int j=1;j<len;j*=2){
   Z next=value;
   if(w>=j&&w<len)next=value+buf[w-j];
   __syncthreads();buf[w]=value=next;__syncthreads();
 }
 if(w<D)partial[w*D*D+idx]=buf[w+2*edge]-(w?buf[w-1]:Z{});
}
__global__ void ballsums(const Z*src,Z*dest,int nk){
 Z z{};
 for(int i=threadIdx.x;i<nk;i+=blockDim.x)z=z+src[blockIdx.x*nk+i];
 double x=reduce(z.x,false),y=reduce(z.y,false);
 if(!threadIdx.x)dest[blockIdx.x]=Z{x,y};
}
__global__ void screen(Config r,const Z*u,const Z*p,const Z*S,Z*out,double g,double gp,
                       int a,int b,int center,int edge){
 int j=blockIdx.x*128+threadIdx.x,m=r.m;
 if(j>=2*edge+1)return;
 int w=(j-edge+center+m)%m;
 Z U[NCH]={},P[NCH]={};
 for(int i=-2;i<=2;i++)for(int k=-2;k<=2;k++){
   int x=a+i,y=b+k;
   auto z=obs(r,(w*m+(y+m)%m)*m+(x+m)%m,u,p,S,g,gp);
   Z raw=phase2(-x*y),xy=phase2(x*k)*raw;
   for(int s=0;s<5;s++){
      Z weight=((k+s)%5==0?1.:chi)*(phase2(s*i)*xy);
      U[s]=U[s]+weight*z.u;P[s]=P[s]+weight*z.p;
   }
   Z weight=(k?chi:1.)*raw;
   U[5]=U[5]+weight*z.u;P[5]=P[5]+weight*z.p;
   weight=(k?chi:1.)*(phase2(a*k)*raw);
   U[6]=U[6]+weight*z.u;P[6]=P[6]+weight*z.p;
   if(!i&&!k){U[7]=raw*z.u;P[7]=raw*z.p;}
 }
 for(int s=0;s<NCH;s++){
   double scale=s==7?1.:1./(5*(1+4*chi*chi));
   out[s*(2*edge+1)+j]=scale*U[s];
   out[(s+NCH)*(2*edge+1)+j]=scale*P[s];
 }
}
__global__ void signal(Config r,const Z*u,Z*out,double g){
 int a=blockIdx.x*256+threadIdx.x,m=r.m;if(a>=m)return;
 Z z{};
 for(int x=-2;x<=2;x++)for(int y=-2;y<=2;y++){
   int i=(a*m+(y+m)%m)*m+(x+m)%m;
   z=z+(y?chi:1.)*u[i];
 }
 out[a]=(1./(5*(1+4*chi*chi)*g))*z;
}
__global__ void sumrows(Row*part,Row*out,int nb){
 int a=blockIdx.x;
 for(int k=0;k<F;k++){
  double s=0.;
  for(int j=threadIdx.x;j<nb;j+=256)s=k>=F-2?fmax(s,part[a*nb+j].y[k]):s+part[a*nb+j].y[k];
  double v=reduce(s,k>=F-2);if(threadIdx.x==0)out[a].y[k]=v;
 }
}
double osc(int t){return (t+4)%4==0||(t+4)%4==3?1.:1+.04*(.2*log(84.79318771573914)-.8);}
// Synthesize all five cell components by three unnormalized inverse Fourier sums.
// Modes are stored in signed harmonic order. The last transform uses the W harmonics.
__global__ void transform_y(int m,int n,const Z*src,const Z*waves,Z*dest){
 int a=blockIdx.x*256+threadIdx.x;
 if(a>=m*n*n)return;
 int y=a%m,i=a/m%n,w=a/(m*n);Z sum{};
 for(int j=0;j<n;j++)sum=sum+src[((w*n+i)*n+j)*5+y%5]*waves[j*m+y];
 dest[a]=sum;
}
__global__ void transform_x(int m,int n,const Z*src,const Z*waves,Z*dest){
 int a=blockIdx.x*256+threadIdx.x;
 if(a>=m*m*n)return;
 int x=a%m,y=a/m%m,w=a/(m*m);Z sum{};
 for(int i=0;i<n;i++)sum=sum+src[(w*n+i)*m+y]*waves[i*m+x];
 dest[a]=sum;
}
__global__ void transform_w(int m,int n,const Z*src,const Z*waves,Z*dest){
 int a=blockIdx.x*256+threadIdx.x;
 if(a>=m*m*m)return;
 int w=a/(m*m),xy=a%(m*m);Z sum{};
 for(int j=0;j<n;j++)sum=sum+src[j*m*m+xy]*waves[j*m+w];
 dest[a]=sum;
}
void prepareMomentum(Config r,int M,int L,double c2,double amp,double s,double mu,double k,double shift,double sx0,double mx0,Z*workspace,Z*dest,Z*position){
 using T=complex<double>;
 int n=2*M+1,m=r.m;
 vector<Z> waves(n*m),values(n*n*n*5);
 vector<T> X(n),A(n),modes(n*n*n*5),displacement(n*n*n*5);
 vector<double>spectrum(n*(M*M+1));
 for(auto& val:spectrum)cin>>val;
 if(!cin)exit(10);
 vector<double> q(n),disp(n);
 double e=r.e,h=r.h,K=r.k,H=r.H;
 double ratio=1+.04*(.2*log(84.79318771573914)-.8),g[4]={1,ratio,ratio,1};
 double n0=0,n1=0;
 for(int i=0;i<n;i++){
   double a=2*pi*(i-M)/L,b=h*a;
   q[i]=a;
   for(int j=0;j<m;j++){double z=b*(j<=m/2?j:j-m);waves[i*m+j]=Z{cos(z),sin(z)};}
   X[i]=polar(exp(-.25*pow(a/sx0,2)),30*hypot(mx0,sqrt(c2)*a));
   A[i]=polar(exp(-.25*pow((a-k)/s,2)),30*hypot(mu,sqrt(c2)*a)+shift*a);
   disp[i]=4*K*pow(sin(b/2),2)+4*H*pow(sin(2.5*b),2);
   n0+=abs(X[i]);n1+=abs(A[i]);
 }
 for(int i=0;i<n;i++){X[i]/=n0;A[i]*=amp/n1;}
 ifstream tab("cell.txt");
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int b=0;b<5;b++){
   double root,wt;tab>>root>>wt;
   T mode[5];for(auto&z:mode){double x,y;tab>>x>>y;z=T(x,y);}
   double l=disp[i]+disp[j]+K*(2*cos(h*q[i])+2*cos(h*q[j])-root);
   for(int w=0;w<n;w++){
      double f=h*(l+disp[w])/(e*e);
      double p=1,B=0,z=0,d=1;
      for(int v=0;v<4;v++){
        double t=f*g[v]*g[v],step=h/(g[v]*g[(v+1)%4]);
        z-=t*p;d-=t*B;
        p+=step*z;B+=step*d;
      }
      if(!(abs(.5*(p+d))<1&&B>0&&tab))exit(7);
      T rho=(polar(1.,-acos(.5*(p+d)))-p)/B-.5*f;
      int rad=(i-M)*(i-M)+(j-M)*(j-M);
      T phi=rad>M*M?T{}:spectrum[w*(M*M+1)+rad]*polar(1.,34.35*acos(.5*(p+d))/(4*h));
      for(int y=0;y<5;y++)displacement[((w*n+i)*n+j)*5+y]+=phi*mode[y];
      T base=phi*rho;
      for(int y=0;y<5;y++)modes[((w*n+i)*n+j)*5+y]+=base*mode[y];
   }
 }
 for(int i=0;i<values.size();i++)values[i]=Z{modes[i].real(),modes[i].imag()};
 Z *a,*b,*c;
 OK(cudaMalloc(&a,sizeof(Z)*waves.size()));
 OK(cudaMalloc(&b,sizeof(Z)*values.size()));
 OK(cudaMalloc(&c,sizeof(Z)*m*n*n));
 OK(cudaMemcpy(a,waves.data(),sizeof(Z)*waves.size(),cudaMemcpyHostToDevice));
 OK(cudaMemcpy(b,values.data(),sizeof(Z)*values.size(),cudaMemcpyHostToDevice));
 transform_y<<<(m*n*n+255)/256,256>>>(m,n,b,a,c);
 transform_x<<<(m*m*n+255)/256,256>>>(m,n,c,a,workspace);
 transform_w<<<(m*m*m+255)/256,256>>>(m,n,workspace,a,dest);
 for(int i=0;i<values.size();i++)values[i]=Z{displacement[i].real(),displacement[i].imag()};
 OK(cudaMemcpy(b,values.data(),sizeof(Z)*values.size(),cudaMemcpyHostToDevice));
 transform_y<<<(m*n*n+255)/256,256>>>(m,n,b,a,c);
 transform_x<<<(m*m*n+255)/256,256>>>(m,n,c,a,workspace);
 transform_w<<<(m*m*m+255)/256,256>>>(m,n,workspace,a,position);
 OK(cudaMemset(workspace,0,sizeof(Z)*m*m*m));
 OK(cudaFree(a));OK(cudaFree(b));OK(cudaFree(c));
}

int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 1;
 int d,L,M,steps,spacing;double k,gamma,amp,s,mu,alpha,c2,linear,nom,drift,origin,sx0,mx0;
 if(!(cin>>d>>L>>M>>k>>gamma>>steps>>spacing>>amp>>s>>mu>>alpha>>c2>>linear>>nom>>drift>>origin>>sx0>>mx0))return 1;
 int m=5*d*L;if(m%10||1LL*m*m*m>2000000000)return 2;
 int N=m*m*m;
 double e=1./d,h=.2*e,w=K*e*e;
 Config r{m,m,N,d,gamma,h,e,w,1+K-w,alpha};
 int blocks=(N+255)/256,nb=(m*m/25+7)/8;
 int side=40*d+1,nball=(side*side*side+255)/256;

 Z *u,*p,*S,*X,*W,*sensor;double *q,*prev,*R;Row*part,*out;int *bad,guard=steps+1;
 for(Z**x:{&u,&p,&S})OK(cudaMalloc(x,16ULL*N));
 for(double**x:{&q,&prev,&R}){OK(cudaMalloc(x,8ULL*N));OK(cudaMemset(*x,0,8ULL*N));}
 OK(cudaMemset(S,0,16ULL*N));
 for(Z**x:{&X,&W,&sensor})OK(cudaMalloc(x,32ULL*m*NCH));
 OK(cudaMalloc(&part,sizeof(Row)*max(nb*m,5*nball)));OK(cudaMalloc(&out,sizeof(Row)*m));
 OK(cudaMalloc(&bad,4));OK(cudaMemcpy(bad,&guard,4,cudaMemcpyHostToDevice));
 Z*scan;OK(cudaMalloc(&scan,16ULL*side*side*side));
 vector<Z> hx(m),hw(m),sig(m),det(2*m*NCH);
 for(int j=0;j<m;j++){
    double sx=0,sw=0,ax=0,bx=0,aw=0,bw=0;
    for(int a=-M;a<=M;a++){
      double z=2*pi*a/L;
      double x=exp(-.25*(z*z)/(sx0*sx0)),y=exp(-.25*(z-k)*(z-k)/(s*s));
      double lin=z*(j<=m/2?j:j-m)*h,ph=30*hypot(mx0,sqrt(c2)*z)+lin,phz=30*hypot(mu,sqrt(c2)*z)+lin;
      sx+=x;sw+=y;ax+=x*cos(ph);bx+=x*sin(ph);
      aw+=y*cos(phz+linear*z);bw+=y*sin(phz+linear*z);
    }
    hx[j]=Z{ax/sx,bx/sx};hw[j]=Z{amp*aw/sw,amp*bw/sw};
 }
 OK(cudaMemcpy(X,hx.data(),16ULL*m,cudaMemcpyHostToDevice));
 OK(cudaMemcpy(W,hw.data(),16ULL*m,cudaMemcpyHostToDevice));
 init<<<blocks,256>>>(r,u,X,W);
 prepareMomentum(r,M,L,c2,amp,s,mu,k,linear,sx0,mx0,S,p,u);previous<<<blocks,256>>>(r,u,p,bad);
 ofstream archive("aperture.bin",ios::binary);
 vector<Row> rows(m);
 for(int t=0;t<=steps;t++){
   if(gamma)prepare<<<blocks,256>>>(r,q,S);
   if(t%spacing==0||t==steps){
    OK(cudaMemcpy(&guard,bad,4,cudaMemcpyDeviceToHost));
    if(guard<=t){printf("STOP %d\n",guard);break;}
    double g=osc(t),gp=osc(t-1),time=h*t;
    profile<<<dim3(nb,m),256>>>(r,u,p,q,S,part,g,gp);
    sumrows<<<m,256>>>(part,out,nb);
    signal<<<(m+255)/256,256>>>(r,u,sensor,g);
    OK(cudaMemcpy(rows.data(),out,sizeof(Row)*m,cudaMemcpyDeviceToHost));
    OK(cudaMemcpy(sig.data(),sensor,16ULL*m,cudaMemcpyDeviceToHost));
    Row total={};double si=0,ci=0,sq=0,cq=0,sp=0,cp=0;
    for(int a=0;a<m;a++){
      double z=2*pi*a/m;
      si+=sin(z)*rows[a].y[0];ci+=cos(z)*rows[a].y[0];sq+=sin(z)*rows[a].y[1];cq+=cos(z)*rows[a].y[1];
      sp+=sin(z)*rows[a].y[6];cp+=cos(z)*rows[a].y[6];
      for(int j=0;j<F;j++)total.y[j]=j<F-2?total.y[j]+rows[a].y[j]:max(total.y[j],rows[a].y[j]);
    }
    double xi=atan2(si,ci)*L/(2*pi),xc=atan2(sq,cq)*L/(2*pi);
    double xp=atan2(sp,cp)*L/(2*pi);
    vector<double> loc={nom*(time-34.35),origin+drift*time,xc,xi,0.};
    int center[4];
    for(int j=0;j<4;j++)center[j]=(llround(loc[j]/h)%m+m)%m;
    int4 centers=make_int4(center[0],center[1],center[2],center[3]);
    ball<<<dim3(nball,5),256>>>(r,u,p,S,part,g,gp,centers,(llround(xp/h)%m+m)%m);
    sumrows<<<5,256>>>(part,out,nball);
    Row cavity[5];OK(cudaMemcpy(cavity,out,5*sizeof(Row),cudaMemcpyDeviceToHost));
    printf("D %d",t);
    for(int j=0;j<F;j++)printf(" %.17g",total.y[j]/(j<F-2?N:1));
    printf(" %.17g %.17g %.17g %.17g",xc,xi,hypot(sq,cq)/total.y[1],hypot(si,ci)/total.y[0]);
    for(auto z:loc){
      int j=floor(z/h);double f=z/h-j;
      Z a=sig[(j%m+m)%m],b=sig[((j+1)%m+m)%m];
      printf(" %.17g %.17g",(1-f)*a.x+f*b.x,(1-f)*a.y+f*b.y);
    }
    for(int j=0;j<4;j++)for(int i=0;i<4;i++)
      printf(" %.17g",cavity[j].y[i]/total.y[i==3?1:i]);
    int j=floor(xp/h);double frac=xp/h-j;
    Z a=sig[(j%m+m)%m],b=sig[((j+1)%m+m)%m];
    printf(" %.17g %.17g %.17g %.17g",xp,hypot(sp,cp)/total.y[6],(1-frac)*a.x+frac*b.x,(1-frac)*a.y+frac*b.y);
    for(int i=0;i<4;i++)printf(" %.17g",cavity[4].y[i]/total.y[i==3?1:i]);
    printf("\n");fflush(stdout);
    if(time>26.999&&time<42.001){
       int reach=lround(4.5/h),range=lround(4/h),D=2*range+1;
       if(D>m||D>321)exit(12);
       int index=lround(time*10);
       int np=(nom==0||index==294)?2:1;
       int has=(index>=294&&index<=393);
       int header[3]={index,np,has};
       archive.write((char*)header,sizeof(header));
       for(auto &pos:offsets){
         int ax=pos[0],ay=pos[1],az=pos[2];
         screen<<<(2*reach+128)/128,128>>>(r,u,p,S,sensor,g,gp,ax,ay,az,reach);
         size_t count=sizeof(Z)*(2*reach+1)*NCH*np;
         OK(cudaMemcpy(det.data(),sensor,count,cudaMemcpyDeviceToHost));
         archive.write((char*)det.data(),count);
         if(has){
           int lanes=D<=256?512:1024;
           prefix<<<D*D,lanes>>>(r,u,p,S,scan,g,gp,ax,ay,az);
           ballsums<<<D,256>>>(scan,sensor,D*D);
           OK(cudaMemcpy(det.data(),sensor,16ULL*D,cudaMemcpyDeviceToHost));
           for(int a=0;a<D;a++){
             double w[]={det[a].x/total.y[0],det[a].y/total.y[1]};
             archive.write((char*)w,sizeof(w));
           }
         }
       }
       if(!archive)exit(17);
    }
   }
   if(t==steps)break;
   double f=.2*log(t%4==0||t%4==3?84.79318771573914:35.209983648649875)-.8;
   if(gamma){
    update<true><<<blocks,256>>>(r,f,t,u,p,q,prev,S,R,bad);
    finish<<<blocks,256>>>(r,t,R,prev,p,bad);
   }else update<false><<<blocks,256>>>(r,f,t,u,p,q,prev,S,R,bad);
   swap(u,p);swap(q,prev);
 }
 OK(cudaGetLastError());OK(cudaDeviceSynchronize());
}
