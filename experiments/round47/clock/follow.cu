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
struct Row{double E,D,Q[5],P[5],R[26];};
__device__ void links(int i,int m,int n,int* a){
 int r=i%5,j=i/5,x=j%m,y=j/m%m,w=j/(m*m),A=5*m,B=m*A;
 a[0]=i+(x==m-1?5-A:5);a[1]=i+(x?-5:A-5);
 a[2]=i+(y==m-1?A-B:A)+(r+x)%5-r;
 a[3]=i+(y?-A:B-A)+(r+m-x)%5-r;
 a[4]=i+(w==n-1?B*(1-n):B);a[5]=i+(w?-B:(n-1)*B);
}
__global__ void advance(double* u,double* p,double* f,int m,int n,int s,double dt){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i>=m*m*n*5)return;
 int a[6];links(i,m,n,a);
 double x=u[i],v=0;
 for(int j=0;j<6;j++)v+=u[a[j]];
 v+=(s*s-1)*(u[a[4]]+u[a[5]]-2*x);
 f[i]=2*x-p[i]+dt*dt*(v+(-7+.1*log(fmax(x*x,1e-100)))*x);
}
__global__ void readout(double* u,double* p,double* f,int m,int n,int s,double dt,Row* rows){
 int k=blockIdx.x,t=threadIdx.x;
 __shared__ double e[256],d[256],R[26];
 if(t<26)R[t]=0;
 __syncthreads();
 double E=0,D=0;
 for(int q=t;q<m*m;q+=256){
   int x=q%m,y=q/m;
   if(x>m/2)x-=m;
   if(y>m/2)y-=m;
   double U=0,V=0,H=0;
   for(int r=0;r<5;r++){
     int i=(k*m*m+q)*5+r,a[6];links(i,m,n,a);
     double z=u[i],v=(f[i]-p[i])/(2*dt);
     if(!q){rows[k].Q[r]=z;rows[k].P[r]=v;}
     U+=z;V+=v;H+=z*z+v*v;
     E+=v*v+z*z*(1.1-.1*log(fmax(z*z,1e-100)));
     for(int l=0;l<6;l++){double h=u[a[l]]-z;E+=.5*(l<4?1:s*s)*h*h;}
   }
   double delta=H-(U*U+V*V)/5;
   D+=delta;
   if(x*x+y*y<=25)atomicAdd(R+x*x+y*y,delta);
 }
 e[t]=E;d[t]=D;
 __syncthreads();
 for(int j=128;j;j/=2){
   if(t<j){e[t]+=e[t+j];d[t]+=d[t+j];}
   __syncthreads();
 }
 if(t==0){rows[k].E=e[0];rows[k].D=d[0];}
 if(t<26)rows[k].R[t]=R[t];
}
void test(int m,int length,int s,int duration,double v,double eps,int d){
 int n=length*s,N=5*m*m*n;
 double dt=1./d,B=2*acos(-1.)/5,a=.1,g=1/sqrt(1-v*v),b=hypot(a,B/2),F=sqrt(1+2*b+a);
 double *u,*p,*f;
 CK(cudaMalloc(&u,N*8));CK(cudaMalloc(&p,N*8));CK(cudaMalloc(&f,N*8));
 Row* rows;CK(cudaMalloc(&rows,n*sizeof(Row)));
 vector<Row> buf(n);
 vector<double> init(N);
 for(int frame=0;frame<2;frame++){
   double t=-dt*frame;
   for(int k=0;k<n;k++){
     double w=remainder(k,n)/s,W=g*(w-v*t),T=g*(t-v*w),q=osc(T);
     for(int j=0;j<m*m;j++){
       double x=remainder(j%m,m),y=remainder(j/m,m),R=x*x+y*y;
       for(int r=0;r<5;r++)
         init[(k*m*m+j)*5+r]=exp(-.5*a*(R+W*W))*q+eps*exp(-.5*(b*R+a*W*W))*cos(B*r+F*T-.5*B*x*y);
     }
   }
   CK(cudaMemcpy(frame?p:u,init.data(),8*N,cudaMemcpyHostToDevice));
 }
 double X=0;
 for(int t=0;t<=d*duration;t++){
    advance<<<(N+255)/256,256>>>(u,p,f,m,n,s,dt);
    if(t%(d/5)==0){
       readout<<<n,256>>>(u,p,f,m,n,s,dt,rows);
       CK(cudaGetLastError());CK(cudaMemcpy(buf.data(),rows,n*sizeof(Row),cudaMemcpyDeviceToHost));
       C E=0,D=0;
       double en=0,dn=0,core=0,slab=0;
       for(int k=0;k<n;k++){
         C theta=polar(1.,5*B*k/n);
         E+=buf[k].E*theta;D+=buf[k].D*theta;
         en+=buf[k].E;dn+=buf[k].D;
       }
       X+=remainder(n*arg(E)/(5*B)-X,n);
       double gap=remainder(n*arg(D)/(5*B)-X,n)/s;
       for(int k=0;k<n;k++){
         double dx=remainder(k-X,n)/s;
         if(abs(dx)<=5)slab+=buf[k].D; for(int r=0;r<=25&&r+dx*dx<=25.000000001;r++)core+=buf[k].R[r];
       }
       C c=0,z=0;
       int j=floor(X);
       for(int l=-1;l<=2;l++){
          double weight=1.;
          for(int i=-1;i<=2;i++)if(i!=l)weight*=(X-j-i)/(l-i);
          auto& R=buf[((j+l)%n+n)%n];
          for(int r=0;r<5;r++){
            c+=weight*C(R.Q[r],-R.P[r]/sqrt(1.3))/5.;
            z+=weight*R.Q[r]*polar(1.,-B*r)/(2.5*eps);
          }
       }
       printf("%d %d %d %d %.6f %.6f %d %d %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g\n",m,length,s,duration,v,eps,d,t/(d/5),X/s,gap,en/s,core/dn,arg(c),abs(c),arg(z),abs(z),dn/s,slab/dn);
    }
    double* tmp=p;p=u;u=f;f=tmp;
 }
 CK(cudaFree(p));CK(cudaFree(u));CK(cudaFree(f));CK(cudaFree(rows));
 fflush(stdout);
 fprintf(stderr,"completed m=%d W=%d refine=%d duration=%d v=%.3f\n",m,length,s,duration,v);
}
int main(int argc,char**argv){
 int count;CK(cudaGetDeviceCount(&count));if(count!=1)return 3;
 cudaDeviceProp props;CK(cudaGetDeviceProperties(&props,0));fprintf(stderr,"device %s\n",props.name);
 int m,L,s,T,d;double v,e;
 while(cin>>m>>L>>s>>T>>v>>e>>d)test(m,L,s,T,v,e,d);
}
