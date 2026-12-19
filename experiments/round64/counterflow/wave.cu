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
struct Model{int M,N,axis,mix,dual,r2,ctr[3];double dt,v,h,c2,K,g,F;};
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
    double cp=(m.mix==1&&q2<=m.r2&&q2+1+2*d<=m.r2)?0:m.K;
    double cm=(m.mix==1&&q2<=m.r2&&q2+1-2*d<=m.r2)?0:m.K;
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
__global__ void exchange(double*u,double*v,double*U,double*V,Model m,int axis,int power,int stage,int*stats){
    int idx=blockIdx.x*blockDim.x+threadIdx.x;
    if(idx>=m.N)return;
    int M=m.M,l=idx/P,r=idx%P,x[3]={l%M,l/M%M,l/M/M};
    if(radius2(x,m)>m.r2)return;
    int cell=5*(x[(axis+1)%3]%5)+x[(axis+2)%3]%5;
    int digit=routeDigit[((power+2)*10+stage)*25+cell];
    int j=digit?(axis+(digit-1)/2)%3:axis;
    int n=digit?(digit%2?-1:1):0;
    int z[3]={r%5,r/5%5,r/25},a=(j+1)%3,b=(j+2)%3;
    z[a]=(z[a]+3*n*x[b]+10*M)%5;z[b]=(z[b]-3*n*x[a]+10*M)%5;
    x[j]=(x[j]+M+n)%M;
    if(radius2(x,m)>m.r2){
        if(!r)atomicAdd(stats,1);
        return;
    }
    int k=((x[2]*M+x[1])*M+x[0])*P+25*z[2]+5*z[1]+z[0];
    if(!r&&idx!=k)atomicAdd(stats+3,1);
    double s=u[idx],t=v[idx];
    u[idx]=U[k];v[idx]=V[k];U[k]=s;V[k]=t;
}
__global__ void onsite(double*u,double*v,double*U,double*V,Model m){
    int idx=blockIdx.x*blockDim.x+threadIdx.x;
    if(idx>=m.N)return;
    int M=m.M,l=idx/P,x[3]={l%M,l/M%M,l/M/M};
    if(radius2(x,m)>m.r2)return;
    double s=u[idx],t=v[idx];u[idx]=U[idx];v[idx]=V[idx];U[idx]=s;V[idx]=t;
}
__global__ void meter(double*u,double*v,Model m,const int*dz,double*out){
    __shared__ double vec[256];
    int t=threadIdx.x;double val=0;
    for(int i=blockIdx.x*blockDim.x+t;i<m.N;i+=blockDim.x*gridDim.x){
        double e=0;rhs(u,i,m,dz,e);val+=e+v[i]*v[i];
    }
    vec[t]=val;
    for(int s=128;s;s/=2){__syncthreads();if(t<s)vec[t]+=vec[t+s];}
    if(!t)out[blockIdx.x]=vec[0]*m.h*m.h*m.h/P;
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
struct Cache{int axis=-1,rate=-1;double* snapshot[8][2]{};};
void test(int axis,int a,int b,int rate,double lambda,const int*dz,Cache& cache){
 Model m{};m.r2=-1;
 m.h=.2;m.dual=1;m.K=.25;m.dt=.2;m.v=.35;
 m.M=150;m.axis=axis;m.mix=abs(rate)>=100?2:1;m.c2=1.01;
 m.g=1/sqrt(1-m.v*m.v/m.c2);m.F=sqrt(1.3+m.K*lambda);
 int M=m.M,N=m.N=P*M*M*M,count=(M*M*M+127)/128,blocks=(N+255)/256;
 double *u,*v,*w,*q,*Q,*U,*V; Row*rows;
 for(auto ptr:{&u,&v,&w,&q,&U,&V}){CK(cudaMalloc(ptr,8LL*N));}
 CK(cudaMalloc(&Q,8*(4*M+1)));CK(cudaMalloc(&rows,count*sizeof(Row)));
 vector<Row> buf(count);vector<double> oscbuf(4*M+1);
 int *map,*stats;double* scratch;
 CK(cudaMalloc(&map,4*(N/P)));CK(cudaMalloc(&stats,5*4));CK(cudaMemset(stats,0,5*4));
 CK(cudaMalloc(&scratch,2048*8));
 auto readH=[&](double*u,double*v){
    meter<<<2048,256>>>(u,v,m,dz,scratch);
    double work[2048];CK(cudaMemcpy(work,scratch,sizeof(work),cudaMemcpyDeviceToHost));
    double sum=0;for(double x:work)sum+=x;return sum;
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
    m.r2=-1;
    if(!pilot&&rate>0){
        CK(cudaMemcpy(U,u,8LL*N,cudaMemcpyDeviceToDevice));
        CK(cudaMemcpy(V,v,8LL*N,cudaMemcpyDeviceToDevice));
    }else if(!pilot){
        CK(cudaMemset(U,0,8LL*N));CK(cudaMemset(V,0,8LL*N));
    }
    double E=0,A=0;
    auto H=[&](){ E=readH(u,v); A=pilot?0:readH(U,V); return E+A; };
    double h0=H(),sw=0,swabs=0,gw=0,gwabs=0;
    double e0=E,a0=A,es=0,eg=0,esa=0,ega=0;
    int frame=0;
    for(int tick=0;tick<=300;tick++){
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
           for(double y:sum){if(!isfinite(y))exit(5);printf(" %.17g",y);}
           double ht=H();
           int stat[5];CK(cudaMemcpy(stat,stats,sizeof(stat),cudaMemcpyDeviceToHost));
           if(stat[4])exit(12);
           printf(" %.17g %.17g %.17g %.17g %.17g %.17g %d %d %d %d %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g\n",h0,ht,sw,swabs,gw,gwabs,stat[0],stat[1],stat[2],stat[3],e0,a0,E,A,es,eg,esa,ega);
         }
       }
       if(tick==300)break;
       int op=tick>=50?(tick-50)/15:-1,offset=tick>=50?(tick-50)%15:-1;
       bool active=op>=0&&op<12;
       bool pulse=active&&offset<10;
       int R=(abs(rate)%100)*5;
       int r2=(pulse&&rate!=0)?R*R:-1;
       double current=0;bool measured=false;
       if(m.r2!=r2){
          if(!pilot)current=H();
          if(pulse)for(int j=0;j<3;j++)m.ctr[j]=(int)round(m.v*tick*m.dt*(axis==3?1./sqrt(3.):double(j==axis))/m.h);
          m.r2=r2;
          if(!pilot){
              double before=current,prev=E;
              current=H();es+=E-prev;esa+=abs(E-prev);sw+=current-before;swabs+=abs(current-before);measured=true;
          }
       }
       if(!pilot&&pulse){
          int k=op%4,j=(op/4+1+k%2)%3,n=k==0?a:k==1?b:k==2?-a:-b;
          if(n&&(offset<9||abs(n)==2)){
              if(!measured)current=H();
              double prev=E;
              exchange<<<blocks,256>>>(u,v,U,V,m,j,n,offset,stats);
              onsite<<<blocks,256>>>(u,v,U,V,m);
              double change=H()-current;eg+=E-prev;ega+=abs(E-prev);gw+=change;gwabs+=abs(change);
          }
       }
       kick<<<blocks,256>>>(u,v,w,m,dz,m.dt);swap(u,w);
       kick<<<blocks,256>>>(u,v,nullptr,m,dz,m.dt);
       if(!pilot){
          kick<<<blocks,256>>>(U,V,q,m,dz,m.dt);swap(U,q);
          kick<<<blocks,256>>>(U,V,nullptr,m,dz,m.dt);
       }
    }
 }
 CK(cudaFree(map));CK(cudaFree(stats));CK(cudaFree(scratch));
 for(auto ptr:{u,v,w,q,Q,U,V}){CK(cudaFree(ptr));}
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
 Cache cache; int axis,a,b,gap;double lambda;
 while(cin>>axis>>a>>b>>gap>>lambda){
   for(auto&v:g)cin>>v.x>>v.y;
   CK(cudaMemcpyToSymbol(cell,g,sizeof(g)));
   test(axis,a,b,gap,lambda,dz,cache);
 }
 for(auto& row:cache.snapshot)for(auto p:row)if(p)CK(cudaFree(p));
 CK(cudaFree(dz));
}
