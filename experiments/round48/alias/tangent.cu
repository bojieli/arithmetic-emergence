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
struct Row{double val[12];};
template<int P> __device__ void links(int i,int m,int n,int* a){
 int r=i%P,j=i/P,x=j%m,y=j/m%m,w=j/(m*m),A=P*m,B=m*A;
 a[0]=i+(x==m-1?P-A:P);a[1]=i+(x?-P:A-P);
 a[2]=i+(y==m-1?A-B:A)+(r+x)%P-r;
 a[3]=i+(y?-A:B-A)+(r+m-x)%P-r;
 a[4]=i+(w==n-1?B*(1-n):B);a[5]=i+(w?-B:(n-1)*B);
}
constexpr int P=20;
__global__ void advance(double2* u,double2* p,double2* f,int m,int n,int s,double dt){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i>=m*m*n*P)return;
 int a[6];links<P>(i,m,n,a);
 double2 x=u[i],v{};
 for(int j=0;j<6;j++){v.x+=u[a[j]].x;v.y+=u[a[j]].y;}
 v.x+=(s*s-1)*(u[a[4]].x+u[a[5]].x-2*x.x);
 v.y+=(s*s-1)*(u[a[4]].y+u[a[5]].y-2*x.y);
 double c=-7+.1*log(fmax(x.x*x.x,1e-100));
 f[i].x=2*x.x-p[i].x+dt*dt*(v.x+c*x.x);
 f[i].y=2*x.y-p[i].y+dt*dt*(v.y+(c+(x.x*x.x>1e-100?.2:0))*x.y);
}
__constant__ double Ctab[P],Stab[P];
__global__ void observe(double2*u,double2*p,double2*f,int m,int n,int s,double dt,Row* rows){
 int k=blockIdx.x,t=threadIdx.x;
 __shared__ double L[12][256];
 double stats[12]={};
 for(int q=t;q<m*m;q+=256){
   int i=(k*m*m+q)*P;
   double A[P],V[P];
   for(int r=0;r<P;r++){
     A[r]=u[i+r].y;V[r]=(f[i+r].y-p[i+r].y)/(2*dt);
     stats[11]+=A[r]*A[r]+V[r]*V[r];
   }
   for(int l=0;l<=P/2;l++){
     double a=0,b=0,c=0,d=0;
     for(int r=0;r<P;r++){
       double co=Ctab[(r*l)%P],si=Stab[(r*l)%P];
       a+=A[r]*co;b+=A[r]*si;c+=V[r]*co;d+=V[r]*si;
     }
     stats[l]+=(l&&l<P/2?2.:1.)*(a*a+b*b+c*c+d*d)/P;
   }
 }
 for(int i=0;i<12;i++)L[i][t]=stats[i];
 for(int j=128;j;j/=2){__syncthreads();if(t<j)for(int i=0;i<12;i++)L[i][t]+=L[i][t+j];}
 if(!t)for(int i=0;i<12;i++)rows[k].val[i]=L[i][0]/(s*P);
}
void test(double v,double eps,int side,int d){
 constexpr int m=20,length=241,s=4,duration=600,n=length*s,N=P*m*m*n;
 double dt=1./d,B=2*acos(-1.)/5,a=.1,g=1/sqrt(1-v*v),b=hypot(a,B/2),F=sqrt(1+2*b+a);
 double2 *u,*p,*f;
 CK(cudaMalloc(&u,N*16));CK(cudaMalloc(&p,N*16));CK(cudaMalloc(&f,N*16));
 Row* rows;CK(cudaMalloc(&rows,n*sizeof(Row)));
 vector<Row> buf(n);
 vector<double2> init(N);
 for(int frame=0;frame<2;frame++){
   double t=-dt*frame;
   for(int k=0;k<n;k++){
     double w=remainder(k,n)/s,W=g*(w-v*t),T=g*(t-v*w),q=osc(T);
     for(int j=0;j<m*m;j++){
       double x=remainder(j%m,m),y=remainder(j/m,m),R=x*x+y*y;
       for(int r=0;r<P;r++){
         double h=exp(-.5*(b*R+a*W*W));
         init[(k*m*m+j)*P+r]=make_double2(exp(-.5*a*(R+W*W))*q+eps*h*cos(B*(r%5)+F*T-.5*B*x*y),h*cos(2*acos(-1.)*(side*r%P)/P+F*T-.5*B*x*y));
       }
     }
   }
   CK(cudaMemcpy(frame?p:u,init.data(),16*N,cudaMemcpyHostToDevice));
 }
 for(int t=0;t<=d*duration;t++){
    advance<<<(N+255)/256,256>>>(u,p,f,m,n,s,dt);
    if(t%(20*d)==0){
       observe<<<n,256>>>(u,p,f,m,n,s,dt,rows);
       CK(cudaGetLastError());CK(cudaMemcpy(buf.data(),rows,n*sizeof(Row),cudaMemcpyDeviceToHost));
       double sum[12]={};
       for(int k=0;k<n;k++)for(int j=0;j<12;j++)sum[j]+=buf[k].val[j];
       printf("%.6f %.9g %d %d %d",v,eps,side,d,t/d);
       for(double z:sum){if(!isfinite(z))exit(4);printf(" %.17g",z);}
       printf("\n");
    }
    double2* tmp=p;p=u;u=f;f=tmp;
 }
 CK(cudaFree(p));CK(cudaFree(u));CK(cudaFree(f));CK(cudaFree(rows));
 fflush(stdout);
 fprintf(stderr,"done tangent v=%.2f eps=%.3g side=%d d=%d\n",v,eps,side,d);
}
int main(){
 int count;CK(cudaGetDeviceCount(&count));if(count!=1)return 3;
 double ct[P],st[P];
 for(int i=0;i<P;i++){ct[i]=cos(2*acos(-1.)*i/P);st[i]=sin(2*acos(-1.)*i/P);}
 CK(cudaMemcpyToSymbol(Ctab,ct,sizeof(ct)));CK(cudaMemcpyToSymbol(Stab,st,sizeof(st)));
 int side,d;double v,e;
 while(cin>>v>>e>>side>>d)test(v,e,side,d);
}
