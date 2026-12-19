#include <cuda_runtime.h>
#include <cstdlib>
#include <cstdio>

#include <iostream>
#include <iomanip>
#include <vector>
#include <cmath>
#include <complex>
#include <array>
using namespace std;
using C=complex<double>;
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
#define CK(x) do{auto status=(x);if(status!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(status));exit(2);}}while(0)
constexpr int P=125, D=37;
constexpr double B=1.2566370614359172;
struct Model{int M,N,axis,mix,dual,core,global_route,r2,ctr[3];double dt,v,h,c2,K,g,F,eps;};
struct Row{double val[D];};
__constant__ double2 cell[25],phase[5];
__constant__ int message[P*4];
__device__ inline int center(int x,int M){return x>M/2?x-M:x;}
__device__ inline double sq(double x){return x*x;}
__device__ inline double direction(int axis,int j){return axis==3?1/sqrt(3.):axis==j;}
__global__ void init(double*u,Model m,double t,double*Q){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=m.N)return;
 int r=i%P,l=i/P,x[3]={l%m.M,l/m.M%m.M,l/m.M/m.M},z[3]={r%5,r/5%5,r/25};
 double R2=0;int coord=0;
 for(int j=0;j<3;j++){
    int c=center(x[j],m.M);R2+=sq(c*m.h);
    if(m.axis==3||m.axis==j)coord+=c;
 }
 double q=coord*m.h/(m.axis==3?sqrt(3.):1.),T=m.g*(t-m.v*q/m.c2);
 R2+=sq(m.g*(q-m.v*t))-q*q;
 double co=cos(m.F*T),si=sin(m.F*T),tag=0;
 for(int j=0;j<3;j++)if(m.mix||j==2){
    double2 h=cell[x[(j+1)%3]%5+5*(x[(j+2)%3]%5)],a=phase[z[j]];
    tag+=(h.x*a.x-h.y*a.y)*co-(h.x*a.y+h.y*a.x)*si;
 }
 u[i]=exp(-.05*R2/m.c2)*(Q[coord+2*m.M]+m.eps*tag/(m.mix?sqrt(3.):1.));
}
__device__ inline int delta(int a,int M){return a>M/2?a-M:a<-M/2?a+M:a;}
__device__ inline int radius2(const int x[3],Model m){
    int total=0;
    for(int j=0;j<3;j++){int d=delta(x[j]-m.ctr[j],m.M);total+=d*d;}
    return total;
}

__device__ inline double rhs(double*u,int i,Model m,const int* zshift,double& en){
 int r=i%P,l=i/P,M=m.M,x=l%M,y=l/M%M,w=l/M/M;
 double val=u[i],lap=0;
 int pos[3]={x,y,w},step=P;int q2=radius2(pos,m);
 const int *dz=zshift+((x%5+5*(y%5)+25*(w%5))*P+r)*6;
 for(int j=0;j<3;j++){
    int k=pos[j];
    double a=u[i+step*(k+1==M?1-M:1)+dz[2*j]]-val;
    double b=u[i+step*(k==0?M-1:-1)+dz[2*j+1]]-val;
    int d=delta(k-m.ctr[j],M);
    double cp=(q2<=m.r2&&q2+1+2*d<=m.r2)?0:m.K;
    double cm=(q2<=m.r2&&q2+1-2*d<=m.r2)?0:m.K;
    lap+=cp*a+cm*b;en+=.5*(cp*a*a+cm*b*b);
    if(m.dual){
       a=u[i+step*(k+5>=M?5-M:5)]-val;
       b=u[i+step*(k<5?M-5:-5)]-val;
       lap+=a+b;en+=.5*(a*a+b*b);
    }
    step*=M;
 }
 double lgt=.1*log(fmax(val*val,1e-100));
 en+=val*val*(1.1-lgt);
 return lap+val*(lgt-1);
}
__global__ void initvel(double*u,double*v,Model m,const int*dz){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=m.N)return;
 double dummy=0;v[i]=(u[i]-v[i])/m.dt+.5*m.dt*rhs(u,i,m,dz,dummy);
}
__global__ void kick(double*u,double*v,double*w,Model m,const int*dz,double dt){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=m.N)return;
 double dummy=0;
 double p=v[i]+.5*dt*rhs(u,i,m,dz,dummy);
 v[i]=p;if(w)w[i]=u[i]+dt*p;
}
constexpr int K=12;
struct Stats{double val[K];};
__global__ void pilotStats(double*u,double*v,Model m,double time,const int*dz,Stats*out){
    __shared__ double table[K][128];
    int l=blockIdx.x*blockDim.x+threadIdx.x;
    double data[K]={};
    if(l<m.N/P){
        int M=m.M,x[3]={l%M,l/M%M,l/M/M};
        double dist=0;for(int j=0;j<3;j++)dist+=sq(remainder(m.h*x[j]-time*m.v*(j==0),m.M*m.h));
        double mu=0,mv=0;
        for(int r=0;r<P;r++){mu+=u[l*P+r];mv+=v[l*P+r];}
        mu/=P;mv/=P;
        double ca[3]={},sa[3]={},cb[3]={},sb[3]={};
        for(int r=0;r<P;r++){
            int i=l*P+r;
            double a=u[i]-mu,b=v[i]-mv;
            data[0]+=a*a;data[1]+=b*b;
            int z[3]={r%5,r/5%5,r/25};
            for(int j=0;j<3;j++){
                double2 h=phase[z[j]];
                ca[j]+=a*h.x;sa[j]+=a*h.y;
                cb[j]+=b*h.x;sb[j]+=b*h.y;
            }
        }
        for(int j=0;j<3;j++){
            data[2]+=2*(sq(ca[j])+sq(sa[j]))/P;
            data[3]+=2*(sq(cb[j])+sq(sb[j]))/P;
            data[4]+=2*(ca[j]*sb[j]-sa[j]*cb[j])/P;
            data[9+j]=2*(sq(ca[j])+sq(sa[j])+sq(cb[j])+sq(sb[j]))/P;
        }
        data[5]=P*(mu*mu+mv*mv);
        data[6]=dist<=36?data[0]+data[1]:0;
        data[7]=(data[0]+data[1])*cos(5*B*x[0]/M);
        data[8]=(data[0]+data[1])*sin(5*B*x[0]/M);
    }
    for(int j=0;j<K;j++)table[j][threadIdx.x]=data[j];
    for(int d=64;d;d/=2){__syncthreads();if(threadIdx.x<d)for(int j=0;j<K;j++)table[j][threadIdx.x]+=table[j][threadIdx.x+d];}
    if(!threadIdx.x)for(int j=0;j<K;j++)out[blockIdx.x].val[j]=table[j][0]*m.h*m.h*m.h/P;
}
__global__ void energy(double*u,double*v,Model m,const int*dz,double*out){
   __shared__ double V[256];int t=threadIdx.x;double z=0;
   for(int j=blockIdx.x*blockDim.x+t;j<m.N;j+=blockDim.x*gridDim.x){
      double e=0;rhs(u,j,m,dz,e);z+=e+v[j]*v[j];
   }
   V[t]=z;
   for(int j=128;j;j/=2){__syncthreads();if(t<j)V[t]+=V[t+j];}
   if(!t)out[blockIdx.x]=V[0]*m.h*m.h*m.h/P;
}
void test(int key,double rate,double speed,double eps,double dt,double lambda,const int*dz){
 Model m{};m.r2=-1;m.h=.2;m.dual=1;m.K=.25;m.dt=.2;m.v=speed;
 m.M=150;m.axis=0;m.mix=1;m.c2=1.01;m.eps=eps;
 m.g=1/sqrt(1-m.v*m.v/m.c2);m.F=sqrt(1.3+m.K*lambda);
 int M=m.M,N=m.N=P*M*M*M,count=(M*M*M+127)/128,blocks=(N+255)/256;
 double *u,*v,*w,*Q,*scratch;Stats *rows;
 for(auto ptr:{&u,&v,&w})CK(cudaMalloc(ptr,8LL*N));
 CK(cudaMalloc(&scratch,2048*8));CK(cudaMalloc(&rows,count*sizeof(Stats)));CK(cudaMalloc(&Q,8*(4*M+1)));
 vector<Stats> buf(count);vector<double> oscbuf(4*M+1);
 for(int frame=0;frame<2;frame++){
    double t=-m.dt*frame;
    for(int k=-2*M;k<=2*M;k++)oscbuf[k+2*M]=osc(m.g*(t-m.v*(m.h*k)/m.c2));
    CK(cudaMemcpy(Q,oscbuf.data(),oscbuf.size()*8,cudaMemcpyHostToDevice));
    init<<<blocks,256>>>(frame?v:u,m,t,Q);
 }
 initvel<<<blocks,256>>>(u,v,m,dz);
 m.K=rate;m.dt=dt;
 int interval=lround(5/dt);
 for(int t=0;t<=24*interval;t++){
    if(t%interval==0){
       pilotStats<<<count,128>>>(u,v,m,t*m.dt,dz,rows);
       CK(cudaMemcpy(buf.data(),rows,count*sizeof(Stats),cudaMemcpyDeviceToHost));
       double sum[K]={};for(auto&r:buf)for(int j=0;j<K;j++)sum[j]+=r.val[j];
       energy<<<2048,256>>>(u,v,m,dz,scratch);
       double work[2048],E=0;CK(cudaMemcpy(work,scratch,sizeof(work),cudaMemcpyDeviceToHost));
       for(double x:work)E+=x;
       printf("%d %.17g %.17g %.17g %.17g %d %.17g",key,rate,speed,eps,dt,5*(t/interval),E);
       for(double x:sum)printf(" %.17g",x);
       printf("\n");
    }
    if(t==24*interval)break;
    kick<<<blocks,256>>>(u,v,w,m,dz,m.dt);swap(u,w);
    kick<<<blocks,256>>>(u,v,nullptr,m,dz,m.dt);
 }
 for(double*x:{u,v,w,Q,scratch})CK(cudaFree(x));
 CK(cudaFree(rows));fflush(stdout);
 fprintf(stderr,"done k=%.6g v=%.2g eps=%.2g dt=%.1g\n",rate,speed,eps,dt);
}
int mod(int a){return (a%5+5)%5;}
int main(){
 int count;CK(cudaGetDeviceCount(&count));if(count!=1)return 3;
 vector<int> shifts(P*P*6);int routes[P*4];double2 g[25],ph[5];
 for(int i=0;i<5;i++)ph[i]=make_double2(cos(B*i),sin(B*i));
 for(int r=0;r<P;r++){
   int z[3]={r%5,r/5%5,r/25};
   for(int j=1;j<=4;j++)routes[(j-1)*P+r]=mod(z[0]+j)+5*mod(z[1]+j)+25*mod(z[2]+j);
   for(int q=0;q<P;q++){
     int x[3]={q%5,q/5%5,q/25};
     for(int j=0;j<3;j++)for(int sign=0;sign<2;sign++){
       int h[3]={z[0],z[1],z[2]},a=(j+1)%3,b=(j+2)%3,s=sign?-3:3;
       h[a]=mod(z[a]+s*x[b]);h[b]=mod(z[b]-s*x[a]);
       shifts[(q*P+r)*6+j*2+sign]=h[0]+5*h[1]+25*h[2]-r;
     }
   }
 }
 int*dz;CK(cudaMalloc(&dz,4*shifts.size()));CK(cudaMemcpy(dz,shifts.data(),4*shifts.size(),cudaMemcpyHostToDevice));
 CK(cudaMemcpyToSymbol(phase,ph,sizeof(ph)));CK(cudaMemcpyToSymbol(message,routes,sizeof(routes)));

 int key;double rate,speed,eps,dt,lambda;
 while(cin>>key>>rate>>speed>>eps>>dt>>lambda){
   for(auto&v:g)cin>>v.x>>v.y;
   CK(cudaMemcpyToSymbol(cell,g,sizeof(g)));
   test(key,rate,speed,eps,dt,lambda,dz);
 }
 CK(cudaFree(dz));
}
