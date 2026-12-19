#include <cuda_runtime.h>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <vector>
using namespace std;
#define OK(x) do{auto t_status=(x);if(t_status!=cudaSuccess){cerr<<cudaGetErrorString(t_status)<<endl;return 1;}}while(0)
const int N=80,M=10,H=10,L=5*M*H*N;
constexpr double K=.20890894205034952;
__device__ int id(int x,int y,int r,int w){
 return 5*(((w+N)%N*H+(y+H)%H)*M+(x+M)%M)+(r+50)%5;
}
__global__ void step(const double *bg,double2*z,double2*p,int t){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=L)return;
 int r=i%5,x=i/5%M,y=i/(5*M)%H,w=i/(5*M*H);
 double b=bg[(8*w+t%8)*2]+(((x+y+w)%2)?-1:1)*bg[(8*w+t%8)*2+1];
 double g=-.8+.2*log(fabs(b));
 double2 u=z[i],a=p[i];
 double fx=g*u.x,fy=g*u.y;
 for(int stride=1;stride<=5;stride+=4)for(int d=-stride;d<=stride;d+=2*stride){
  double c=stride==1?K:1;
  int edges[3]={id(x+d,y,r,w),id(x,y+d,r+d*x,w),id(x,y,r,w+d)};
  for(int j:edges){
   fx+=c*(z[j].x-u.x);
   fy+=c*(z[j].y-u.y);
  }
 }
 p[i]=make_double2(2*u.x-a.x+.04*fx,2*u.y-a.y+.04*fy);
}
__global__ void logsample(const double2*z,double2*data,int t){
 int k=threadIdx.x;
 if(k<4)data[4*t+k]=z[id(k%2,0,3,(k/2)*(N/2))];
}
int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 double2 *z,*p,*a;double *bg;
 OK(cudaMalloc(&z,sizeof(double2)*L));OK(cudaMalloc(&p,sizeof(double2)*L));OK(cudaMalloc(&a,sizeof(double2)*4097*4));OK(cudaMalloc(&bg,sizeof(double)*N*16));
 double q,m,n;
 cout<<setprecision(17);
 while(cin>>q>>m>>n){
  vector<double>b(N*16);for(auto&v:b)cin>>v;
  vector<double2>u(L),v(L),h(4097*4);
  for(int i=0;i<L;i++){
   double t=q*(i/(M*H*5)),x=cos(t),y=sin(t);
   u[i]=make_double2(x,y);v[i]=make_double2(m*x-n*y,n*x+m*y);
  }
  OK(cudaMemcpy(z,u.data(),L*sizeof(double2),cudaMemcpyHostToDevice));
  OK(cudaMemcpy(p,v.data(),L*sizeof(double2),cudaMemcpyHostToDevice));
  OK(cudaMemcpy(bg,b.data(),N*16*sizeof(double),cudaMemcpyHostToDevice));
  for(int j=0;j<=4096;j++){
   logsample<<<1,4>>>(z,a,j);
   step<<<(L+255)/256,256>>>(bg,z,p,j);
   swap(z,p);
  }
  OK(cudaGetLastError());OK(cudaMemcpy(h.data(),a,h.size()*sizeof(double2),cudaMemcpyDeviceToHost));
  for(auto z:h)cout<<z.x<<" "<<z.y<<"\n";
 }
}
