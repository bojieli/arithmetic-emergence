#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
#define CK(x) do{cudaError_t e_=(x);if(e_!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e_));exit(1);}}while(0)
struct Spec {int L,Z,M,q,b,variant;double dt,h,k,K,amp,pr,pi;};
__constant__ double mode[5],co[5],si[5];
__device__ int p5(int x){return ((x%5)+5)%5;}
__host__ __device__ double bump(int x,int y,double w,int b){
    double g=(x-b)*(x-b)+y*y+w*w;return g>36?0.:exp(-g/8.);
}
__device__ double shape(int x,int y,int q){
    return exp(-(x*x+y*y)/32.)*(q?mode[p5(x)]:1.);
}
__global__ void init(Spec a,double* u,double* p,double2* v,double2* z){
    int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=a.M)return;
    int L=a.L,x=i%L-L/2,y=i/L%L-L/2;double w=(i/(L*L)-a.Z/2)*a.h;
    u[i]=.5+a.amp*bump(x,y,w,a.b);p[i]=.5;
    double f=shape(x,y,a.q)*exp(-(w+4)*(w+4)/12.5);
    double c=f*cos(a.k*(w+4)),s=f*sin(a.k*(w+4));v[i]=make_double2(c,s);
    z[i]=make_double2(c*a.pr-s*a.pi,s*a.pr+c*a.pi);
}
__global__ void evolve(Spec a,double* u,double* p,double2* v,double2* z,double r){
    int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=a.M)return;
    int L=a.L,x=i%L,y=i/L%L,w=i/(L*L),l=L*L;
    int xm=x?i-1:i+L-1,xp=x==L-1?i+1-L:i+1;
    int ym=y?i-L:i+l-L,yp=y==L-1?i+L-l:i+L;
    int wm=w?i-l:i+a.M-l,wp=w==a.Z-1?i+l-a.M:i+l;
    double H=1/(a.h*a.h),D=a.dt*a.dt,b=u[i],lg=log(b*b),s=.8-.1*lg;
    double lap=(u[xm]-b)+(u[xp]-b)+(u[ym]-b)+(u[yp]-b)+H*((u[wm]-b)+(u[wp]-b));
    p[i]=2*b-p[i]+D*(lap-b+.1*b*lg);
    double2 f=v[i],j=v[ym],k=v[yp];
    int ph=(x%5)*a.q;
    double ar=v[xm].x+v[xp].x+co[ph]*(k.x+j.x)-si[ph]*(k.y-j.y)-4*f.x+H*(v[wm].x+v[wp].x-2*f.x);
    double ai=v[xm].y+v[xp].y+co[ph]*(k.y+j.y)+si[ph]*(k.x-j.x)-4*f.y+H*(v[wm].y+v[wp].y-2*f.y);
    double speed=a.variant==1?s/r:1.,mass=a.variant==2?s+(s/r-1)*a.K:s;
    double2 g=z[i];z[i]=make_double2(2*f.x-g.x+D*(speed*ar-mass*f.x),2*f.y-g.y+D*(speed*ai-mass*f.y));
}
__global__ void observe(Spec a,const double2* v,double4* store){
    __shared__ double4 vals[256];
    int tid=threadIdx.x,i=blockIdx.x*blockDim.x+tid;
    double4 row=make_double4(0.,0.,0.,0.);
    if(i<a.L*a.L){
        int x=i%a.L-a.L/2,y=i/a.L-a.L/2;
        auto f=v[i+a.L*a.L*(a.Z/2+int(4/a.h))];double w=shape(x,y,a.q),power=f.x*f.x+f.y*f.y;
        row=make_double4(w*f.x,w*f.y,power,x*power);
    }
    vals[tid]=row;__syncthreads();
    for(int h=128;h>0;h/=2){
        if(tid<h){auto b=vals[tid+h];vals[tid].x+=b.x;vals[tid].y+=b.y;vals[tid].z+=b.z;vals[tid].w+=b.w;}
        __syncthreads();
    }
    if(!tid)store[blockIdx.x]=vals[0];
}
double potential(double u){return .05*u*u*(1-log(u*u));}
double excess(double peak,double h,double dt){
    double sum=0;
    for(int x=-6;x<=6;x++)for(int y=-6;y<=6;y++)for(int i=-int(6/h);i<=int(6/h);i++){
        double d=peak*bump(x,y,h*i,0);
        sum+=2.5*h*(d*d/(dt*dt)+.5*d+potential(.5+d)-potential(.5));
    }return sum;
}
void suite(int L,int extent,double dt,double h,int b,int offset,int num){
    int Z=round(extent/h),M=L*L*Z,T=round(20/dt),B=(M+255)/256,H=(L*L+255)/256;
    double target=excess(.06,1.,.2),lo=0,hi=1;
    for(int i=0;i<60;i++){double a=.5*(hi+lo);if(excess(a,h,dt)>target)hi=a;else lo=a;}
    double2 *v,*z;double *u,*p;double4 *stats;
    CK(cudaMalloc(&u,8ULL*M));CK(cudaMalloc(&p,8ULL*M));CK(cudaMalloc(&v,16ULL*M));CK(cudaMalloc(&z,16ULL*M));CK(cudaMalloc(&stats,32ULL*T*H));
    vector<double4> out(T*H);
    double carr[]={.6,1.,1.4,.9,1.3};
    for(int probe=offset;probe<offset+num;probe++)for(int type=-1;type<=2;type++){
        int q=probe>2;
        if(!q && type==2)continue;
        double k=carr[probe],K=q?1.0335520108566278:0.;
        double ref=.5,pr=.5,R=.8-.1*log(.25),phi=2*asin(dt*.5*sqrt(R+K+4*pow(sin(k*h/2)/h,2)));
        Spec spec={L,Z,M,q,b,type,dt,h,k,K,type<0?0.:lo,cos(phi),sin(phi)};
        init<<<B,256>>>(spec,u,p,v,z);
        for(int t=0;t<T;t++){
            double lg=log(ref*ref),r=.8-.1*lg;
            evolve<<<B,256>>>(spec,u,p,v,z,r);
            double rn=2*ref-pr+dt*dt*(-ref+.1*ref*lg);pr=ref;ref=rn;
            swap(u,p);swap(v,z);
            observe<<<H,256>>>(spec,v,stats+t*H);
        }
        CK(cudaGetLastError());CK(cudaMemcpy(out.data(),stats,32ULL*T*H,cudaMemcpyDeviceToHost));
        for(int t=0;t<T;t++){
            double4 val={};
            for(int i=0;i<H;i++){auto j=out[t*H+i];val.x+=j.x;val.y+=j.y;val.z+=j.z;val.w+=j.w;}
            if(!isfinite(val.x+val.y+val.z+val.w))exit(3);
            printf("%d %d %.9g %.9g %d %d %d %d %.17g %.17g %.17g %.17g %.17g %.17g\n",L,extent,dt,h,b,probe,type,t+1,lo,target,val.x,val.y,val.z,val.w);
        }
        fflush(stdout);
    }
    CK(cudaFree(u));CK(cudaFree(p));CK(cudaFree(v));CK(cudaFree(z));CK(cudaFree(stats));
    fprintf(stderr,"completed L=%d ext=%d dt=%g h=%g b=%d probes=%d\n",L,extent,dt,h,b,num);
}
int main(int argc,char** argv){
    int count;CK(cudaGetDeviceCount(&count));if(count!=1)return 4;
    double v[5]={1,1,1,1,1},s[5],c[5];
    for(int i=0;i<5;i++){s[i]=sin(2*M_PI*i/5);c[i]=cos(2*M_PI*i/5);}
    for(int t=0;t<150;t++){
        double g[5];for(int i=0;i<5;i++)g[i]=v[(i+1)%5]+v[(i+4)%5]+(4+2*c[i])*v[i];
        for(int i=0;i<5;i++)v[i]=g[i]/g[0];
    }
    CK(cudaMemcpyToSymbol(mode,v,sizeof v));CK(cudaMemcpyToSymbol(co,c,sizeof c));CK(cudaMemcpyToSymbol(si,s,sizeof s));
    if(argc==8)suite(atoi(argv[1]),atoi(argv[2]),atof(argv[3]),atof(argv[4]),atoi(argv[5]),atoi(argv[6]),atoi(argv[7]));
    else {
        for(int b:{2,0,-2})suite(60,60,.2,1.,b,0,5);
        for(int L:{40,100,240})suite(L,L,.2,1.,2,0,5);
    }
}
