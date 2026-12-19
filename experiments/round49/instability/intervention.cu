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
struct Row{double E,D,Q[5],P[5],R[26],M1,M2,I,H;};
__device__ void links(int i,int m,int n,int* a){
 int r=i%5,j=i/5,x=j%m,y=j/m%m,w=j/(m*m),A=5*m,B=m*A;
 a[0]=i+(x==m-1?5-A:5);a[1]=i+(x?-5:A-5);
 a[2]=i+(y==m-1?A-B:A)+(r+x)%5-r;
 a[3]=i+(y?-A:B-A)+(r+m-x)%5-r;
 a[4]=i+(w==n-1?B*(1-n):B);a[5]=i+(w?-B:(n-1)*B);
}
__device__ double divided(double y,double z){
 double big=fmax(fabs(y),fabs(z));
 if(big<1.e-65)return 0.;
 double r=fmin(fabs(y),fabs(z))/big;
 double r2=r*r;
 double h=(r2==1)?1.:(r2==0?0:r2*log(r2)/(r2-1));
 return .05*(y+z)*(1-2*log(big)-h);
}
__device__ double root(double rhs,double z,double dt2,int* fail){
 double y=rhs;
 for(int it=0;it<9;it++){
    double D=divided(y,z);
    double res=y-rhs+dt2*D;
    if(fabs(res)<5.e-15*(fabs(y)+fabs(z)+fabs(rhs))+1.e-60)return y;
    double L=log(fmax(y*y,1.e-130));
    double G=fabs(y-z)>1.e-6*(fabs(y)+fabs(z))?(-.1*y*L-D)/(y-z):-.05*(2+L);
    y-=res/(1+dt2*G);
 }
 atomicAdd(fail,1);return y;
}
__global__ void advance(double* u,double* p,double* f,int m,int n,int s,double dt,int sec,int* fail){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i>=m*m*n*5)return;
 int a[6];links(i,m,n,a);
 double x=u[i],v=0;
 for(int j=0;j<6;j++)v+=u[a[j]];
 v+=(s*s-1)*(u[a[4]]+u[a[5]]-2*x);
 double y=sec?root(2*x-p[i]+dt*dt*(v-7*x),p[i],dt*dt,fail):2*x-p[i]+dt*dt*(v+(-7+.1*log(fmax(x*x,1e-100)))*x);
 if(!(fabs(y)<100.))atomicAdd(fail,1);
 f[i]=y;
}
__global__ void readout(double* u,double* p,double* f,int m,int n,int s,double dt,Row* rows){
 int k=blockIdx.x,t=threadIdx.x;
 __shared__ double e[256],d[256],R[26],m1[256],m2[256],in[256],H0[256];
 if(t<26)R[t]=0;
 __syncthreads();
 double E=0,D=0,T1=0,T2=0,inside=0,invariant=0;
 for(int q=t;q<m*m;q+=256){
   int x=q%m,y=q/m;
   if(x>m/2)x-=m;
   if(y>m/2)y-=m;
   double U=0,V=0,H=0,U1=0,V1=0,I1=0,J1=0,U2=0,V2=0,I2=0,J2=0;
   for(int r=0;r<5;r++){
     int i=(k*m*m+q)*5+r,a[6];links(i,m,n,a);
     double z=u[i],v=(f[i]-p[i])/(2*dt);
     if(!q){rows[k].Q[r]=z;rows[k].P[r]=v;}
     U+=z;V+=v;H+=z*z+v*v;
     double phi=1.2566370614359172*r;
     U1+=z*cos(phi);V1+=v*cos(phi);I1+=z*sin(phi);J1+=v*sin(phi);
     U2+=z*cos(2*phi);V2+=v*cos(2*phi);I2+=z*sin(2*phi);J2+=v*sin(2*phi);
     E+=v*v+z*z*(1.1-.1*log(fmax(z*z,1e-100)));
     double K=z,b=p[i];
     for(int l=0;l<6;l++){double h=u[a[l]]-z;E+=.5*(l<4?1:s*s)*h*h;K-=(l<4?1:s*s)*h;}
     invariant+=((z-b)/dt)*((z-b)/dt)+K*b+.05*z*z*(1-log(fmax(z*z,1.e-130)))+.05*b*b*(1-log(fmax(b*b,1.e-130)));
   }
   double delta=H-(U*U+V*V)/5;
   D+=delta;
   T1+=.4*(U1*U1+I1*I1+V1*V1+J1*J1);
   T2+=.4*(U2*U2+I2*I2+V2*V2+J2*J2);
   inside+=H;
   if(x*x+y*y<=25)atomicAdd(R+x*x+y*y,delta);
 }
 e[t]=E;d[t]=D;m1[t]=T1;m2[t]=T2;in[t]=inside;H0[t]=invariant;
 __syncthreads();
 for(int j=128;j;j/=2){
   if(t<j){e[t]+=e[t+j];d[t]+=d[t+j];m1[t]+=m1[t+j];m2[t]+=m2[t+j];in[t]+=in[t+j];H0[t]+=H0[t+j];}
   __syncthreads();
 }
 if(t==0){rows[k].E=e[0];rows[k].D=d[0];rows[k].M1=m1[0];rows[k].M2=m2[0];rows[k].I=in[0];rows[k].H=H0[0];}
 if(t<26)rows[k].R[t]=R[t];
}
vector<array<double,10>> seeds;
void test(int m,int length,int s,int duration,double v,double eps,int d,int sec,double offset,int carrier,int which){
 int* flag;CK(cudaMalloc(&flag,sizeof(int)));CK(cudaMemset(flag,0,sizeof(int)));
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
     double w=remainder(k,n)/s,W=g*(w-v*t),T=g*(t-v*w),q=osc(T+offset);
     for(int j=0;j<m*m;j++){
       double x=remainder(j%m,m),y=remainder(j/m,m),R=x*x+y*y;
       for(int r=0;r<5;r++)
         {
           double theta=B*r+F*T;
           init[(k*m*m+j)*5+r]=exp(-.5*a*W*W)*(seeds[j][carrier]*q+eps*(seeds[j][2+2*which]*cos(theta)-seeds[j][3+2*which]*sin(theta)));
         }
     }
   }
   CK(cudaMemcpy(frame?p:u,init.data(),8*N,cudaMemcpyHostToDevice));
 }
 double X=0;
 for(int t=0;t<=d*duration;t++){
    advance<<<(N+255)/256,256>>>(u,p,f,m,n,s,dt,sec,flag);
    if(t%d==0){
       readout<<<n,256>>>(u,p,f,m,n,s,dt,rows);
       CK(cudaGetLastError());CK(cudaMemcpy(buf.data(),rows,n*sizeof(Row),cudaMemcpyDeviceToHost));
       C E=0,D=0;
       double en=0,dn=0,core=0,slab=0,one=0,two=0,weight=0,H=0;
       for(int k=0;k<n;k++){
         C theta=polar(1.,5*B*k/n);
         E+=buf[k].E*theta;D+=buf[k].D*theta;
         H+=buf[k].H;one+=buf[k].M1;two+=buf[k].M2;weight+=buf[k].I;en+=buf[k].E;dn+=buf[k].D;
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
       printf("%d %d %d %d %.6f %.6f %d %d %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %d %.6f\n",m,length,s,duration,v,eps,d,t/d,X/s,gap,en/s,core/dn,arg(c),abs(c),arg(z),abs(z),dn/s,slab/dn,one/s,two/s,weight/s,H/s,carrier,double(which));
    }
    double* tmp=p;p=u;u=f;f=tmp;
 }
 int bad=0;CK(cudaMemcpy(&bad,flag,sizeof(int),cudaMemcpyDeviceToHost));CK(cudaFree(flag));if(bad){fprintf(stderr,"root or amplitude failures %d\n",bad);exit(4);}
 CK(cudaFree(p));CK(cudaFree(u));CK(cudaFree(f));CK(cudaFree(rows));
 fflush(stdout);
 fprintf(stderr,"completed m=%d W=%d refine=%d duration=%d v=%.3f\n",m,length,s,duration,v);
}
int main(int argc,char**argv){
 int count;CK(cudaGetDeviceCount(&count));if(count!=1)return 3;
 cudaDeviceProp props;CK(cudaGetDeviceProperties(&props,0));fprintf(stderr,"device %s\n",props.name);
 int m,L,s,T,d,c,j;double v,e;
 cin>>m;seeds.resize(m*m);
 for(auto& x:seeds)for(double& y:x)cin>>y;
 while(cin>>L>>s>>T>>v>>e>>d>>c>>j)test(m,L,s,T,v,e,d,0,0.,c,j);
}
