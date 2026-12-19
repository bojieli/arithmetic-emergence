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
struct Row{double E,D,Q[5],P[5],R[26],M1,M2,I;};
__device__ void links(int i,int m,int n,int* a){
 int r=i%5,j=i/5,x=j%m,y=j/m%m,w=j/(m*m),A=5*m,B=m*A;
 a[0]=i+(x==m-1?5-A:5);a[1]=i+(x?-5:A-5);
 a[2]=i+(y==m-1?A-B:A)+(r+x)%5-r;
 a[3]=i+(y?-A:B-A)+(r+m-x)%5-r;
 a[4]=i+(w==n-1?B*(1-n):B);a[5]=i+(w?-B:(n-1)*B);
}
__global__ void advance(double* u,double* p,double* f,int m,int n,int s,double dt,double* base){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i>=m*m*n*5)return;
 int a[6];links(i,m,n,a);
 double x=u[i],v=0;
 for(int j=0;j<6;j++)v+=u[a[j]];
 v+=(s*s-1)*(u[a[4]]+u[a[5]]-2*x);
 double arg=base?base[i]:x;
 double slope= -7+.1*log(fmax(arg*arg,1e-100));
 if(base&&arg*arg>1e-100)slope+=.2;
 f[i]=2*x-p[i]+dt*dt*(v+slope*x);
}
struct Result{double u,v,p,q,total;};
__global__ void sample(double* u,double* p,double* f,Result* out,int n,double dt,const double* weight){
 int j=blockIdx.x*blockDim.x+threadIdx.x;
 if(j>=400)return;
 Result r={};
 for(int k=0;k<n;k++){
   double a=0,b=0,c=0,d=0;
   for(int z=0;z<5;z++){
     int l=(k*400+j)*5+z;
     double F=1.2566370614359172*z,U=u[l],V=(f[l]-p[l])/(2*dt);
     a+=cos(F)*U;b-=sin(F)*U;c+=cos(F)*V;d-=sin(F)*V;
   }
   r.u+=a*weight[k];r.v+=b*weight[k];r.p+=c*weight[k];r.q+=d*weight[k];
   r.total+=a*a+b*b+c*c+d*d;
 }
 out[j]=r;
}
int main(){
 int count;CK(cudaGetDeviceCount(&count));if(count!=1)return 3;
 int s,d,L,kind;
 double q0,qprev;
 while(cin>>s>>d>>L>>kind>>q0>>qprev){
   int n=L*s,N=2000*n;
   double dt=1./d,B=2*acos(-1.)/5,a=.1,b=hypot(a,B/2),F=sqrt(1+2*b+a);
   vector<double> xs(20),ws(n),init(N),base(N);
   for(double& x:xs)cin>>x;
   double norm=0;
   for(double& x:ws){cin>>x;norm+=x*x;}
   double *u,*p,*f,*A,*P,*Y,*weight;Result* out;
   CK(cudaMalloc(&u,8*N));CK(cudaMalloc(&p,8*N));CK(cudaMalloc(&f,8*N));
   CK(cudaMalloc(&A,8*N));CK(cudaMalloc(&P,8*N));CK(cudaMalloc(&Y,8*N));
   CK(cudaMalloc(&weight,8*n));CK(cudaMalloc(&out,400*sizeof(Result)));
   for(int frame=0;frame<2;frame++){
      double t=-dt*frame,q=osc(t);
      for(int k=0;k<n;k++)for(int j=0;j<400;j++){
        double x=remainder(j%20,20),y=remainder(j/20,20),R=x*x+y*y,w=remainder(k,n)/s;
        double wz=kind?ws[k]:exp(-a*w*w/2);
        for(int z=0;z<5;z++){
           int i=(400*k+j)*5+z;
           base[i]=kind?xs[j%20]*xs[j/20]*ws[k]*(frame?qprev:q0):q*exp(-.5*a*(R+w*w));
           init[i]=wz*exp(-.5*b*R)*cos(B*z+F*t-.5*B*x*y);
        }
      }
      CK(cudaMemcpy(frame?p:u,init.data(),8*N,cudaMemcpyHostToDevice));
      CK(cudaMemcpy(frame?P:A,base.data(),8*N,cudaMemcpyHostToDevice));
   }
   for(double& z:ws)z/=sqrt(norm);
   CK(cudaMemcpy(weight,ws.data(),8*n,cudaMemcpyHostToDevice));
   for(int j=0;j<=1200*d;j++){
      advance<<<(N+255)/256,256>>>(u,p,f,20,n,s,dt,A);
      advance<<<(N+255)/256,256>>>(A,P,Y,20,n,s,dt,nullptr);
      if(j%(120*d)==0){
        sample<<<4,128>>>(u,p,f,out,n,dt,weight);
        Result R[400];CK(cudaMemcpy(R,out,400*sizeof(Result),cudaMemcpyDeviceToHost));
        double amp;CK(cudaMemcpy(&amp,A,sizeof(double),cudaMemcpyDeviceToHost));
        printf("%d %d %d %d %d %.17g",s,d,L,kind,j/d,amp);
        for(auto r:R)printf(" %.17g %.17g %.17g %.17g %.17g",r.u,r.v,r.p,r.q,r.total);
        puts("");fflush(stdout);
      }
      double* tmp=u;u=f;f=p;p=tmp;
      tmp=A;A=Y;Y=P;P=tmp;
   }
   CK(cudaFree(u));CK(cudaFree(p));CK(cudaFree(f));CK(cudaFree(A));CK(cudaFree(P));CK(cudaFree(Y));CK(cudaFree(out));CK(cudaFree(weight));
 }
}
