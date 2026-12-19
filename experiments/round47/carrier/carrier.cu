#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#define CHECK(x) do {cudaError_t z=(x);if(z!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(z));exit(1);}}while(0)
__global__ void step(const double* __restrict__ u,double* __restrict__ prev,int m,int n,int N){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=N)return;
 int r=i%5,j=i/5,x=j%m,y=j/m%m,w=j/(m*m);
 int a=5*m,b=m*a;
 double q=u[i],s=u[i+(x==m-1?5-a:5)]+u[i+(x?-5:a-5)];
 s+=u[i+(y==m-1?a-b:a)+(r+x)%5-r];
 s+=u[i+(y?-a:b-a)+(r+m-x)%5-r];
 s+=u[i+(w==n-1?b-N:b)];
 s+=u[i+(w?-b:N-b)];
 prev[i]=2*q-prev[i]+.04*(s+(-7+.1*log(fmax(q*q,1e-100)))*q);
}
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
struct Obs{double energy,tag,ring[26],u[5],vel[5];};
__global__ void measure(const double*u,const double*prev,int m,int n,int N,Obs*out){
 int w=blockIdx.x,t=threadIdx.x;
 __shared__ double h[256],z[256],ring[121];
 h[t]=z[t]=0;
 int a=5*m,b=m*a;
 for(int k=t;k<m*m;k+=256){
    int x=k%m,y=k/m;
    double A=0,P=0,D=0;
    for(int r=0;r<5;r++){
      int i=b*w+5*k+r;double q=u[i],v=q*q;
      int offsets[6]={x==m-1?5-a:5,x?-5:a-5,(y==m-1?a-b:a)+(r+x)%5-r,(y?-a:b-a)+(r+m-x)%5-r,w==n-1?b-N:b,w?-b:N-b};
      double s=0,e=0;
      for(int j:offsets){double d=u[i+j];s+=d;e+=(d-q)*(d-q);}
      double g=.1*log(fmax(v,1e-100)),vel=(2*q-2*prev[i]+.04*(s+(-7+g)*q))/.4;
      h[t]+=vel*vel+v*(1.1-g)+.5*e;
      A+=q;P+=vel;D+=v+vel*vel;
      if(k==0){out[w].u[r]=q;out[w].vel[r]=vel;}
    }
    double tag=D-(A*A+P*P)/5;z[t]+=tag;
    if(x>m/2)x-=m;if(y>m/2)y-=m;
    if(abs(x)<=5&&abs(y)<=5)ring[(x+5)*11+y+5]=tag;
 }
 __syncthreads();
 for(int a=128;a>0;a/=2){if(t<a){h[t]+=h[t+a];z[t]+=z[t+a];}__syncthreads();}
 if(t==0){out[w].energy=h[0];out[w].tag=z[0];}
 if(t<26){double s=0;for(int i=0;i<121;i++){int x=i/11-5,y=i%11-5;if(x*x+y*y==t)s+=ring[i];}out[w].ring[t]=s;}
}
#include <complex>
using C=std::complex<double>;
void run(int m,int n,double v,int T,double eps){
 int N=5*m*m*n;
 double *a,*b;
 Obs* buf;
 CHECK(cudaMalloc(&a,8ULL*N));CHECK(cudaMalloc(&b,8ULL*N));
 CHECK(cudaMalloc(&buf,sizeof(Obs)*n*(T+1)));
 double B=2*acos(-1.)/5,g=1/sqrt(1-v*v),beta=hypot(.1,B/2),F=sqrt(1+2*beta+.1);
 std::vector<double> temp(N);
 for(int j=0;j<2;j++){
   double t=-j*.2;
   for(int k=0;k<n;k++){
     double w=remainder(k,n),W=g*(w-v*t),s=g*(t-v*w),A=osc(s);
     for(int y=0;y<m;y++)for(int x=0;x<m;x++){
       double X=remainder(x,m),Y=remainder(y,m),R=X*X+Y*Y;
       double u=exp(-.05*(R+W*W))*A,d=eps*exp(-.5*(beta*R+.1*W*W));
       for(int r=0;r<5;r++)temp[5*((k*m+y)*m+x)+r]=u+d*cos(B*r+F*s-.5*B*X*Y);
     }
   }
   CHECK(cudaMemcpy(j?b:a,temp.data(),8ULL*N,cudaMemcpyHostToDevice));
 }
 for(int t=0;t<=5*T;t++){
   if(t%5==0)measure<<<n,256>>>(a,b,m,n,N,buf+n*(t/5));
   if(t<5*T){step<<<(N+255)/256,256>>>(a,b,m,n,N);std::swap(a,b);}
 }
 CHECK(cudaGetLastError());
 std::vector<Obs> host(n*(T+1));CHECK(cudaMemcpy(host.data(),buf,sizeof(Obs)*host.size(),cudaMemcpyDeviceToHost));
 CHECK(cudaFree(a));CHECK(cudaFree(b));CHECK(cudaFree(buf));
 double X=0;
 for(int t=0;t<=T;t++){
    Obs* data=host.data()+n*t;C h=0,z=0,c=0,d=0;
    double H=0,Z=0,core=0;
    for(int k=0;k<n;k++){
       auto p=std::polar(1.,5*B*k/n);
       H+=data[k].energy;Z+=data[k].tag;
       h+=data[k].energy*p;z+=data[k].tag*p;
    }
    X+=remainder(n*arg(h)/(5*B)-X,n);
    double gap=remainder(n*arg(z)/(5*B)-X,n);
    for(int k=0;k<n;k++)for(int r=0;r<26;r++){double dx=remainder(k-X,n);if(dx*dx+r<=25.000000001)core+=data[k].ring[r];}
    int j=floor(X);
    for(int k=-1;k<=2;k++){
       double wt=1;for(int i=-1;i<=2;i++)if(i!=k)wt*=(X-j-i)/(k-i);
       Obs& s=data[((j+k)%n+n)%n];
       for(int r=0;r<5;r++){
         c+=wt*C(s.u[r],-s.vel[r]/sqrt(1.3))/5.;
         d+=wt*s.u[r]*std::polar(1.,-B*r)/(2.5*fabs(eps));
       }
    }
    printf("%d %d %.3f %d %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g\n",m,n,v,t,X,gap,H,core/Z,arg(c),abs(c),arg(d),abs(d),Z);
 }
 fflush(stdout);fprintf(stderr,"done %d %d %.2f %d\n",m,n,v,T);
}
int main(int argc,char**argv){
 int count=0;CHECK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 cudaDeviceProp p; CHECK(cudaGetDeviceProperties(&p,0));fprintf(stderr,"device 0 %s\n",p.name);
 double eps=getenv("TAG_EPS")?atof(getenv("TAG_EPS")):.01;
 for(int i=1;i+3<argc;i+=4)run(atoi(argv[i]),atoi(argv[i+1]),atof(argv[i+2]),atoi(argv[i+3]),eps);
}
