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
struct Model{int M,N,axis,mix,dual,core,global_route,r2,ctr[3];double dt,v,h,c2,K,g,F;};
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
 u[i]=exp(-.05*R2/m.c2)*(Q[coord+2*m.M]+.004*tag/(m.mix?sqrt(3.):1.));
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
__constant__ int routeDigit[2500];
__device__ inline int route(int n,int t,int y,int z,int M){
    return routeDigit[((n+2)*10+t)*25+5*((M+y)%5)+(M+z)%5];
}
__device__ const unsigned char* plan;
static unsigned char* prepare(const int* table){
    vector<unsigned char> blocks(2*50*25*150*150);
    for(int R:{24,36})for(int i=0;i<50;i++)for(int Y=0;Y<5;Y++)for(int Z=0;Z<5;Z++){
        auto base=blocks.data()+((((R==36?50:0)+i)*5+Y)*5+Z)*150*150;
        auto set=[&](int u,int v,int d){
            if(abs(u)>2*R+1||abs(v)>2*R+1||base[(u+74)*150+v+74])exit(33);
            base[(u+74)*150+v+74]=d;
        };
        for(int side:{1,-1}){
            auto raw=[&](int d){return table[i*25+5*((Y+side*d+150)%5)+Z];};
            auto rect=[&](int d,int outer,int A){
                int h=raw(d),dir=(h==2?1:-1);
                for(int t=-A;t<A;t++){
                    set(t*dir,side*d,h);
                    set(-t*dir,side*outer,3-h);
                }
                for(int k=d;k<outer;k++){
                    set(A*dir,side*k,side==1?4:3);
                    set(-A*dir,side*(k+1),side==1?3:4);
                }
            };
            vector<int> rest;int paired=0;
            for(int d=side<0;d<=R;d++){
                int h=raw(d);
                if(h!=1&&h!=2)continue;
                if(d<R&&raw(d+1)==3-h){
                    rect(d,d+1,R+1);paired=1;d++;
                }else rest.push_back(d);
            }
            int rank=0;
            while(!rest.empty()){
                int d=rest.back();rest.pop_back();rank++;
                rect(d,R+rank,R+rank+paired);
            }
        }
        for(int u=-R;u<=R;u++)for(int v=-R;v<=R;v++){
            int h=table[i*25+5*((Y+v+150)%5)+Z];
            if(base[(u+74)*150+v+74]!=(h<=2?h:0))exit(34);
        }
    }
    unsigned char *ptr;
    CK(cudaMalloc(&ptr,blocks.size()));
    CK(cudaMemcpy(ptr,blocks.data(),blocks.size(),cudaMemcpyHostToDevice));
    CK(cudaMemcpyToSymbol(plan,&ptr,sizeof(ptr)));return ptr;
}
__device__ inline int ring(int x[3],Model m,int a,int n,int t,int*stats){
    int b=(a+1)%3,c=(a+2)%3,M=m.M,R=m.core;
    int u=delta(x[a]-m.ctr[a],M),v=delta(x[b]-m.ctr[b],M),w=delta(x[c]-m.ctr[c],M);
    if(abs(w)>R||abs(u)>2*R+1||abs(v)>2*R+1)return 0;
    int code=((R==36?50:0)+(n+2)*10+t)*25+5*(m.ctr[b]%5)+x[c]%5;
    int g=plan[(code*150+u+74)*150+v+74];
    if(g||abs(u)>R||abs(v)>R)return g;
    g=route(n,t,x[b],x[c],M);
    if(g<=2)return 0;
    int y=v,z=w;
    for(int i=0;i<25;i++){
        int h=route(n,t,m.ctr[b]+y,m.ctr[c]+z,M);
        if(h<3){atomicExch(stats+4,1);return 0;}
        if(h<=4)y+=h==3?-1:1;else z+=h==5?-1:1;
        if(abs(y)>R||abs(z)>R)return 0;
        if(y==v&&z==w)return g;
    }
    atomicExch(stats+4,1);return 0;
}
__global__ void makemap(int*map,Model m,int axis,int power,int stage,int*stats){
    int l=blockIdx.x*blockDim.x+threadIdx.x;if(l>=m.N/P)return;
    int M=m.M,x[3]={l%M,l/M%M,l/M/M},z[3]={};
    int digit=m.global_route?route(power,stage,x[(axis+1)%3],x[(axis+2)%3],M):ring(x,m,axis,power,stage,stats);
    if(digit){
        int j=(axis+(digit-1)/2)%3,amount=digit%2?-1:1;
        int i=(j+1)%3,k=(j+2)%3;
        z[i]=(3*amount*x[k]+10*M)%5;z[k]=(-3*amount*x[i]+10*M)%5;
        int d=0;
        for(int j=0;j<3;j++)d=max(d,abs(delta(x[j]-m.ctr[j],M)));
        if(d>m.core)atomicAdd(stats,1);
        atomicMax(stats+1,d);atomicMax(stats+2,radius2(x,m));atomicAdd(stats+3,1);
        x[j]=(x[j]+M+amount)%M;
    }
    map[l]=((x[2]*M+x[1])*M+x[0])*P+25*z[2]+5*z[1]+z[0];
}
__global__ void apply(double*u,double*v,double*w,double*q,int*map,int N){
    int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=N)return;
    int r=i%P,b=map[i/P],s=b%P;
    int k=b-s+(r%5+s%5)%5+5*((r/5%5+s/5%5)%5)+25*((r/25+s/25)%5);
    w[k]=u[i];q[k]=v[i];
}
__global__ void meter(double*u,double*v,Model m,const int*dz,double*out){
    __shared__ double vec[256],ex[256];
    int t=threadIdx.x,M=m.M;double val=0,ext=0;
    for(int i=blockIdx.x*blockDim.x+t;i<m.N;i+=blockDim.x*gridDim.x){
        double e=0;rhs(u,i,m,dz,e);e+=v[i]*v[i];val+=e;
        int l=i/P;
        if(abs(delta(l%M-m.ctr[0],M))>m.core||abs(delta(l/M%M-m.ctr[1],M))>m.core||abs(delta(l/M/M-m.ctr[2],M))>m.core)ext+=e;
    }
    vec[t]=val;ex[t]=ext;
    for(int s=128;s;s/=2){__syncthreads();if(t<s){vec[t]+=vec[t+s];ex[t]+=ex[t+s];}}
    if(!t){double w=m.h*m.h*m.h/P;out[blockIdx.x]=vec[0]*w;out[2048+blockIdx.x]=ex[0]*w;}
}
// One warp handles one visible site's 125 internal values at a time.
__global__ void integrate(double*u,double*p,Model m,double time,double*scratch){
    constexpr int W=8;
    int lane=threadIdx.x%32,warp=threadIdx.x/32;
    double sums[12]={};
    for(int l=blockIdx.x*W+warp;l<m.N/P;l+=gridDim.x*W){
        double a=0,b=0;
        for(int r=lane;r<P;r+=32){a+=u[l*P+r];b+=p[l*P+r];}
        for(int z=16;z;z/=2){
            a+=__shfl_down_sync(0xffffffff,a,z);
            b+=__shfl_down_sync(0xffffffff,b,z);
        }
        if(lane==0){
            int x[3]={l%m.M,l/m.M%m.M,l/m.M/m.M};
            double dist=0;
            for(int j=0;j<3;j++)dist+=sq(remainder(x[j]*m.h-time*m.v*direction(m.axis,j),m.M*m.h));
            a/=P;b/=-P*sqrt(1.3);
            double q=a*a+b*b,r=sqrt(q);
            int k=dist<=36?0:6;
            sums[k]+=a;sums[k+1]+=b;sums[k+2]+=r;
            sums[k+3]+=q*a;sums[k+4]+=q*b;sums[k+5]+=q*r;
        }
    }
    __shared__ double tmp[W][12];
    if(!lane)for(int j=0;j<12;j++)tmp[warp][j]=sums[j];
    __syncthreads();
    if(threadIdx.x<12){
        double t=0;for(int j=0;j<W;j++)t+=tmp[j][threadIdx.x];
        scratch[blockIdx.x*12+threadIdx.x]=t;
    }
}
__global__ void total(double*scratch,double*out){
    int k=threadIdx.x;
    if(k<12){double t=0;for(int j=0;j<2048;j++)t+=scratch[12*j+k];out[k]=t;}
}

__global__ void neutral(double*u,double*p,Model m,double time,double*res){
  __shared__ double V[3][256];int tid=threadIdx.x;
  double a=0,b=0,c=0;
  for(int i=tid;i<4096;i+=256){
     int l=0;double w=0;
     for(int j=2;j>=0;j--){
        double ctr=m.v*time*direction(m.axis,j)/m.h;
        int x=(int)round(ctr)+((i>>(4*j))&15)-8;
        w+=sq(m.h*(x-ctr));l=l*m.M+(x+m.M)%m.M;
     }
     if(w<1.44){
        double mu=0,mv=0;
        for(int z=0;z<P;z++){mu+=u[P*l+z];mv+=p[P*l+z];}
        double weight=sq(1-w/1.44);
        a+=weight*mu;b+=weight*mv;c+=weight*P;
     }
  }
  V[0][tid]=a;V[1][tid]=b;V[2][tid]=c;
  for(int s=128;s;s/=2){__syncthreads();if(tid<s)for(int j=0;j<3;j++)V[j][tid]+=V[j][tid+s];}
  if(tid==0){res[0]=V[0][0]/V[2][0];res[1]=V[1][0]/V[2][0];}
}

__global__ void observe(double*u,double*p,double*U,double*Q,Model m,double time,Row*rows){
 int tid=threadIdx.x,l=blockIdx.x*blockDim.x+tid;
 __shared__ double L[D][128];
 double data[D]={};
 if(l<m.N/P){
   int M=m.M,x[3]={l%M,l/M%M,l/M/M};
   double mu=0,mv=0,Mu=0,Mv=0,dist=0;
   for(int j=0;j<3;j++)dist+=sq(remainder(m.h*x[j]-m.v*time*direction(m.axis,j),M*m.h));
   for(int r=0;r<P;r++){
     int i=l*P+r;
     mu+=u[i];mv+=p[i];Mu+=U[i];Mv+=Q[i];
   }
   mu/=P;mv/=P;Mu/=P;Mv/=P;
   for(int r=0;r<P;r++){
     int i=l*P+r;
     double a=u[i]-mu,b=p[i]-mv,c=U[i]-Mu,d=Q[i]-Mv;
     data[0]+=a*a+b*b;data[1]+=c*c+d*d;
     if(dist<=36){
       data[2]+=a*a+b*b;data[3]+=c*c+d*d;
       int h=l*P+message[r];
       double e=u[h]-mu,g=p[h]-mv;
       data[4]+=a*c+b*d;data[5]+=a*d-b*c;
       // Pair V(r+1) with U(r) by shifting V, equivalently S U with V.
       data[6]+=a*(U[h]-Mu)+b*(Q[h]-Mv);
       data[7]+=e*c+g*d;
       for(int j=1;j<=2;j++){
           int w=l*P+message[r+P*j];
           data[25+j]+=a*(U[w]-Mu)+b*(Q[w]-Mv);
       }
       for(int j=0;j<4;j++){
           int w=l*P+message[r+P*j];
           data[29+j]+=a*(Q[w]-Mv)-b*(U[w]-Mu);
           if(j<2){
              data[33+j]+=a*(u[w]-mu)+b*(p[w]-mv);
              data[35+j]+=a*(p[w]-mv)-b*(u[w]-mu);
           }
       }
       data[8]+=a*c;data[9]+=a*a;data[10]+=c*c;
     }
   }
   data[11]=P*(sq(mu-Mu)+sq(mv-Mv));
   for(int j=0;j<3;j++){
      double phi=5*B*x[j]/M;
      for(int k=0;k<2;k++){
         data[12+6*k+2*j]=data[k]*cos(phi);data[13+6*k+2*j]=data[k]*sin(phi);
      }
   }
   data[24]=P*(mu*mu+mv*mv);data[25]=P*(Mu*Mu+Mv*Mv);
 }
 for(int j=0;j<D;j++)L[j][tid]=data[j];
 for(int d=64;d;d/=2){__syncthreads();if(tid<d)for(int j=0;j<D;j++)L[j][tid]+=L[j][tid+d];}
 if(!tid)for(int j=0;j<D;j++)rows[blockIdx.x].val[j]=L[j][0]*m.h*m.h*m.h/P;
}
int mod(int a){return (a%5+5)%5;}
struct Cache{double clock[302],intrec[1812];int axis=-1,rate=-1;double* snapshot[8][2]{};};
void test(int axis,int a,int b,int rate,double lambda,const int*dz,Cache& cache){
 Model m{};m.r2=-1;
 m.global_route=rate/10000==2;bool tuned=rate/10000==1;
 double K=(rate%10000)/4096.;
 m.core=36;m.h=.2;m.dual=1;m.K=tuned?K:.25;m.dt=.2;m.v=.35;
 m.M=150;m.axis=axis;m.mix=1;m.c2=tuned?1+.04*K:1.01;
 m.g=1/sqrt(1-m.v*m.v/m.c2);m.F=sqrt(1.3+m.K*lambda);
 int M=m.M,N=m.N=P*M*M*M,count=(M*M*M+127)/128,blocks=(N+255)/256;
 double *u,*v,*w,*q,*Q,*clockbuf;CK(cudaMalloc(&clockbuf,302*8));double *intrec,*blocksum;
 CK(cudaMalloc(&intrec,1812*8));CK(cudaMalloc(&blocksum,2048*12*8)); Row*rows;
 for(auto ptr:{&u,&v,&w,&q}){CK(cudaMalloc(ptr,8LL*N));}
 CK(cudaMalloc(&Q,8*(4*M+1)));CK(cudaMalloc(&rows,count*sizeof(Row)));
 vector<Row> buf(count);vector<double> oscbuf(4*M+1);
 int *map,*stats;double* scratch;
 CK(cudaMalloc(&map,4*(N/P)));CK(cudaMalloc(&stats,5*4));CK(cudaMemset(stats,0,5*4));
 CK(cudaMalloc(&scratch,4096*8));
 double ext=0;auto H=[&](){
    meter<<<2048,256>>>(u,v,m,dz,scratch);
    double work[4096];CK(cudaMemcpy(work,scratch,sizeof(work),cudaMemcpyDeviceToHost));
    double sum=0;ext=0;for(int j=0;j<2048;j++){sum+=work[j];ext+=work[j+2048];}return sum;
 };
 for(int pilot=(cache.axis!=axis || cache.rate!=rate);pilot>=0;pilot--){
    if(pilot){
      for(int frame=0;frame<2;frame++){
        double t=-m.dt*frame;
        for(int k=-2*M;k<=2*M;k++){
           double pos=m.h*k/(axis==3?sqrt(3.):1.);
           oscbuf[k+2*M]=osc(m.g*(t-m.v*pos/m.c2));
        }
        CK(cudaMemcpy(Q,oscbuf.data(),oscbuf.size()*8,cudaMemcpyHostToDevice));
        init<<<blocks,256>>>(frame?v:u,m,t,Q);
      }
      initvel<<<blocks,256>>>(u,v,m,dz);
      cache.axis=axis;cache.rate=rate;
    }else{
      CK(cudaMemcpy(u,cache.snapshot[0][0],8LL*N,cudaMemcpyDeviceToDevice));
      CK(cudaMemcpy(v,cache.snapshot[0][1],8LL*N,cudaMemcpyDeviceToDevice));
    }
    m.K=K;m.r2=-1;
    double xs=0,xg=0,xsa=0,xga=0,csa=0,cga=0;double h0=H(),sw=0,swabs=0,gw=0,gwabs=0;
    int frame=0;
    for(int tick=0;tick<=300;tick++){
       if(tick%2==0)neutral<<<1,256>>>(u,v,m,tick*m.dt,clockbuf+tick);
       if(tick%2==0){
          integrate<<<2048,256>>>(u,v,m,tick*m.dt,blocksum);
          total<<<1,32>>>(blocksum,intrec+6*tick);
       }
       if(pilot&&tick==300)CK(cudaMemcpy(cache.intrec,intrec,1812*8,cudaMemcpyDeviceToHost));
       if(pilot&&tick==300)CK(cudaMemcpy(cache.clock,clockbuf,302*8,cudaMemcpyDeviceToHost));
       if(tick%50==0||tick==215){
         auto &snap=cache.snapshot[frame++];
         if(pilot){
           for(int j=0;j<2;j++){
             if(!snap[j])CK(cudaMalloc(&snap[j],8LL*N));
             CK(cudaMemcpy(snap[j],j?v:u,8LL*N,cudaMemcpyDeviceToDevice));
           }
         }else{
           observe<<<count,128>>>(snap[0],snap[1],u,v,m,tick*m.dt,rows);
           CK(cudaGetLastError());CK(cudaMemcpy(buf.data(),rows,count*sizeof(Row),cudaMemcpyDeviceToHost));
           double sum[D]={};for(auto&row:buf)for(int j=0;j<D;j++)sum[j]+=row.val[j];
           printf("%d %d %d %d %d",axis,a,b,rate,tick/5);
           for(int i=0;i<29;i++){if(!isfinite(sum[i]))exit(5);printf(" %.17g",sum[i]);}
           double ht=H();
           int stat[5];CK(cudaMemcpy(stat,stats,sizeof(stat),cudaMemcpyDeviceToHost));
           if(stat[4])exit(12);
           printf(" %.17g %.17g %.17g %.17g %.17g %.17g %d %d %d %d %.17g %.17g %.17g %.17g %.17g %.17g",h0,ht,sw,swabs,gw,gwabs,stat[0],stat[1],stat[2],stat[3],xs,xg,xsa,xga,csa,cga);
           for(int i=29;i<D;i++)printf(" %.17g",sum[i]);
           if(tick==300){
               double series[302];CK(cudaMemcpy(series,clockbuf,302*8,cudaMemcpyDeviceToHost));
               for(double x:cache.clock)printf(" %.17g",x);
               for(double x:series)printf(" %.17g",x);
               double integrated[1812];CK(cudaMemcpy(integrated,intrec,1812*8,cudaMemcpyDeviceToHost));
               for(double x:cache.intrec)printf(" %.17g",x);
               for(double x:integrated)printf(" %.17g",x);
           }
           printf("\n");
         }
       }
       if(tick==300)break;
       int op=tick>=50?(tick-50)/15:-1,offset=tick>=50?(tick-50)%15:-1;
       bool active=op>=0&&op<12;
       bool pulse=active&&offset<10;
       int R=0;
       int r2=pulse?0:-1;
       double current=0;bool measured=false;
       if(m.r2!=r2){
          if(pulse)for(int j=0;j<3;j++)m.ctr[j]=(int)round(m.v*tick*m.dt*(axis==3?1./sqrt(3.):double(j==axis))/m.h);
          if(!pilot)current=H();
          m.r2=r2;
          if(!pilot){
              double before=current,prev=ext;
              current=H();xs+=ext-prev;xsa+=abs(ext-prev);csa+=abs((current-before)-(ext-prev));sw+=current-before;swabs+=abs(current-before);measured=true;
          }
       }
       if(!pilot&&pulse){
          int k=op%4,j=(op/4+1+k%2)%3,n=k==0?a:k==1?b:k==2?-a:-b;
          if(n&&(offset<9||abs(n)==2)){
              if(!measured)current=H();
              double prev=ext;
              makemap<<<(N/P+255)/256,256>>>(map,m,j,n,offset,stats);
              apply<<<blocks,256>>>(u,v,w,q,map,N);swap(u,w);swap(v,q);
              double change=H()-current;xg+=ext-prev;xga+=abs(ext-prev);cga+=abs(change-(ext-prev));gw+=change;gwabs+=abs(change);
          }
       }
       kick<<<blocks,256>>>(u,v,w,m,dz,m.dt);swap(u,w);
       kick<<<blocks,256>>>(u,v,nullptr,m,dz,m.dt);
    }
 }
 CK(cudaFree(intrec));CK(cudaFree(blocksum));CK(cudaFree(clockbuf)); CK(cudaFree(map));CK(cudaFree(stats));CK(cudaFree(scratch));
 for(auto ptr:{u,v,w,q,Q}){CK(cudaFree(ptr));}
 CK(cudaFree(rows));fflush(stdout);
 fprintf(stderr,"done axis=%d a=%d b=%d rate=%d\n",axis,a,b,rate);
}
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
 int table[2500]; for(auto& z:table)cin>>z; CK(cudaMemcpyToSymbol(routeDigit,table,sizeof(table)));
 auto planner=prepare(table); Cache cache; int axis,a,b,gap;double lambda;
 while(cin>>axis>>a>>b>>gap>>lambda){
   for(auto&v:g)cin>>v.x>>v.y;
   CK(cudaMemcpyToSymbol(cell,g,sizeof(g)));
   test(axis,a,b,gap,lambda,dz,cache);
 }
 for(auto& row:cache.snapshot)for(auto p:row)if(p)CK(cudaFree(p));
 CK(cudaFree(planner)); CK(cudaFree(dz));
}
