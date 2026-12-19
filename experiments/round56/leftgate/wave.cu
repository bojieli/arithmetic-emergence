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
constexpr int P=125, D=29;
constexpr double B=1.2566370614359172;
struct Model{int M,N,axis,mix,dual;double dt,v,h,c2,K,g,F;};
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
__device__ inline double rhs(double*u,int i,Model m,const int* zshift,double& en){
 int r=i%P,l=i/P,M=m.M,x=l%M,y=l/M%M,w=l/M/M;
 double val=u[i],lap=0;
 int pos[3]={x,y,w},step=P;
 const int *dz=zshift+((x%5+5*(y%5)+25*(w%5))*P+r)*6;
 for(int j=0;j<3;j++){
    int k=pos[j];
    double a=u[i+step*(k+1==M?1-M:1)+dz[2*j]]-val;
    double b=u[i+step*(k==0?M-1:-1)+dz[2*j+1]]-val;
    lap+=m.K*(a+b);en+=.5*m.K*(a*a+b*b);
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
__global__ void advance(double*u,double*p,double*f,Model m,const int*dz){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=m.N)return;
 double en=0;f[i]=2*u[i]-p[i]+m.dt*m.dt*rhs(u,i,m,dz,en);
}
__global__ void route(double*u,double*p,double*f,double*q,Model m,int axis,int amount,int mode,double time){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=m.N)return;
 int r=i%P,l=i/P,M=m.M,x[3]={l%M,l/M%M,l/M/M},z[3]={r%5,r/5%5,r/25};
 int a=(axis+1)%3,b=(axis+2)%3;
 if(mode>0){
   int co[3],r=mode*5;
   for(int j=0;j<3;j++){
      int ctr=(int)round(time*m.v*direction(m.axis,j)/m.h);
      co[j]=center((x[j]-ctr+M)%M,M);
   }
   int r2=r*r-co[a]*co[a]-co[b]*co[b];
   if(r2<co[axis]*co[axis])amount=0;
   else{
      int h=(int)sqrt((double)r2),period=2*h+1;
      amount=(co[axis]+h+amount+2*period)%period-h-co[axis];
   }
 }
 int twist=3*(mode<0?1:-1)*(amount%5);
 z[a]=(z[a]+twist*x[b]+20*M)%5;z[b]=(z[b]-twist*x[a]+20*M)%5;
 x[axis]=(x[axis]+M+amount)%M;
 int j=((x[2]*M+x[1])*M+x[0])*P+25*z[2]+5*z[1]+z[0];
 f[j]=u[i];q[j]=p[i];
}
__global__ void observe(double*u,double*p,double*f,double*U,double*Q,double*F,Model m,double time,Row*rows){
 int tid=threadIdx.x,l=blockIdx.x*blockDim.x+tid;
 __shared__ double L[D][128];
 double data[D]={};
 if(l<m.N/P){
   int M=m.M,x[3]={l%M,l/M%M,l/M/M};
   double mu=0,mv=0,Mu=0,Mv=0,dist=0;
   for(int j=0;j<3;j++)dist+=sq(remainder(m.h*x[j]-m.v*time*direction(m.axis,j),M*m.h));
   for(int r=0;r<P;r++){
     int i=l*P+r;
     mu+=u[i];mv+=(f[i]-p[i])/(2*m.dt);Mu+=U[i];Mv+=(F[i]-Q[i])/(2*m.dt);
   }
   mu/=P;mv/=P;Mu/=P;Mv/=P;
   for(int r=0;r<P;r++){
     int i=l*P+r;
     double a=u[i]-mu,b=(f[i]-p[i])/(2*m.dt)-mv,c=U[i]-Mu,d=(F[i]-Q[i])/(2*m.dt)-Mv;
     data[0]+=a*a+b*b;data[1]+=c*c+d*d;
     if(dist<=36){
       data[2]+=a*a+b*b;data[3]+=c*c+d*d;
       int h=l*P+message[r];
       double e=u[h]-mu,g=(f[h]-p[h])/(2*m.dt)-mv;
       data[4]+=a*c+b*d;data[5]+=a*d-b*c;
       // Pair V(r+1) with U(r) by shifting V, equivalently S U with V.
       data[6]+=a*(U[h]-Mu)+b*((F[h]-Q[h])/(2*m.dt)-Mv);
       data[7]+=e*c+g*d;
       for(int j=1;j<=2;j++){
           int w=l*P+message[r+P*j];
           data[25+j]+=a*(U[w]-Mu)+b*((F[w]-Q[w])/(2*m.dt)-Mv);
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
struct Cache{int axis=-1;double* snapshot[8][3]{};};
void test(int axis,int a,int b,int mode,double lambda,const int*dz,Cache& cache){
 Model m;
 m.h=.2;m.dual=1;m.K=.25;m.dt=.2;m.v=.35;
 m.M=150;m.axis=axis;m.mix=1;m.c2=1.01;
 m.g=1/sqrt(1-m.v*m.v/m.c2);m.F=sqrt(1.3+m.K*lambda);
 int M=m.M,N=m.N=P*M*M*M,count=(M*M*M+127)/128;
 double *u,*p,*f,*U,*R,*F,*scratch,*Q; Row*rows;
 for(auto ptr:{&u,&p,&f,&U,&R,&F,&scratch}){CK(cudaMalloc(ptr,8LL*N));}
 CK(cudaMalloc(&Q,8*(4*M+1)));CK(cudaMalloc(&rows,count*sizeof(Row)));
 vector<Row> buf(count);vector<double> oscbuf(4*M+1);
 if(cache.axis!=axis){
   for(int frame=0;frame<2;frame++){
    double t=-m.dt*frame;
    for(int k=-2*M;k<=2*M;k++){
       double q=m.h*k/(axis==3?sqrt(3.):1.);
       oscbuf[k+2*M]=osc(m.g*(t-m.v*q/m.c2));
    }
    CK(cudaMemcpy(Q,oscbuf.data(),oscbuf.size()*8,cudaMemcpyHostToDevice));
    init<<<(N+255)/256,256>>>(frame?p:u,m,t,Q);

 }
 int snapshot=0;
 for(int t=0;t<=300;t++){
    advance<<<(N+255)/256,256>>>(u,p,f,m,dz);
    if(t%50==0||t==215){
       double*src[3]={u,p,f};
       for(int j=0;j<3;j++){
          auto &dst=cache.snapshot[snapshot][j];
          if(!dst)CK(cudaMalloc(&dst,8LL*N));
          CK(cudaMemcpy(dst,src[j],8LL*N,cudaMemcpyDeviceToDevice));
       }
       snapshot++;
    }
    swap(p,u);swap(u,f);
 }
 cache.axis=axis;
 }
 CK(cudaFree(u));CK(cudaFree(p));CK(cudaFree(f));
 CK(cudaMemcpy(U,cache.snapshot[0][0],8LL*N,cudaMemcpyDeviceToDevice));
 CK(cudaMemcpy(R,cache.snapshot[0][1],8LL*N,cudaMemcpyDeviceToDevice));
 int frame=0;
 for(int t=0;t<=300;t++){
    for(int i=0;i<12;i++)if(t==50+15*i){
       int j=i%4,dir=(i/4+1+j%2)%3,n=j==0?a:j==1?b:j==2?-a:-b;
       route<<<(N+255)/256,256>>>(U,R,F,scratch,m,dir,n,mode,t*m.dt);
       swap(U,F);swap(R,scratch);
    }
    advance<<<(N+255)/256,256>>>(U,R,F,m,dz);
    if(t%50==0||t==215){
       u=cache.snapshot[frame][0];p=cache.snapshot[frame][1];f=cache.snapshot[frame][2];frame++;
       observe<<<count,128>>>(u,p,f,U,R,F,m,t*m.dt,rows);
       CK(cudaGetLastError());CK(cudaMemcpy(buf.data(),rows,count*sizeof(Row),cudaMemcpyDeviceToHost));
       double sum[D]={};for(auto&v:buf)for(int j=0;j<D;j++)sum[j]+=v.val[j];
       printf("%d %d %d %d %d",axis,a,b,mode,t/5);
       for(double y:sum){if(!isfinite(y))exit(5);printf(" %.17g",y);}
       printf("\n");
    }
    swap(R,U);swap(U,F);
 }
 for(auto ptr:{U,R,F,scratch,Q}){CK(cudaFree(ptr));}
 CK(cudaFree(rows));fflush(stdout);
 fprintf(stderr,"done axis=%d a=%d b=%d mode=%d\n",axis,a,b,mode);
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
 Cache cache; int axis,a,b,gap;double lambda;
 while(cin>>axis>>a>>b>>gap>>lambda){
   for(auto&v:g)cin>>v.x>>v.y;
   CK(cudaMemcpyToSymbol(cell,g,sizeof(g)));
   test(axis,a,b,gap,lambda,dz,cache);
 }
 for(auto& row:cache.snapshot)for(auto p:row)if(p)CK(cudaFree(p));
 CK(cudaFree(dz));
}
