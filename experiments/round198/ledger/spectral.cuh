#include <cufft.h>
#include <array>
#include <complex>
#include <cassert>
#define FFT(x) do{auto rc=x;if(rc!=CUFFT_SUCCESS){cerr<<"FFT error "<<int(rc)<<" line "<<__LINE__<<endl;exit(4);}}while(0)
using Complex=complex<double>;
using Matrix=array<array<Complex,5>,5>;
struct Mode5 {double val; double2 projector[5];};
struct Transfer{double f[4];};
void eigen(Config c,int r,Mode5*buf){
 double maxerr=0;
 for(int j=0;j<c.M/5;j++){
   double k=2*pi*j/(c.M/5.);
   Matrix m={},u={};
   for(int i=0;i<5;i++){
     u[i][i]=1.;
     m[i][i]=c.K*(4.-2.*cos(2*pi*r*i/5.))+4.*c.H*pow(sin(.5*k),2);
     m[i][(i+1)%5]=-polar(c.K,i==4?k:0.);
     m[i][(i+4)%5]=-polar(c.K,i==0?-k:0.);
   }
   Matrix input=m;
   for(int iter=0;iter<20;iter++){
     double largest=0.;
     for(int p=0;p<4;p++)for(int q=p+1;q<5;q++){
       double s0=abs(m[p][q]);
       largest=max(largest,s0);if(s0<2.e-17)continue;
       Complex phase=conj(m[p][q])/s0;
       double a=m[p][p].real(),b=m[q][q].real(),x=(b-a)/(2*s0);
       double t=copysign(1.,x)/(abs(x)+hypot(1.,x)),co=1/sqrt(1+t*t),si=co*t;
       for(int l=0;l<5;l++){
          if(l!=p&&l!=q){
           auto e=m[l][p],g=m[l][q]*phase;
           m[l][p]=co*e-si*g;m[l][q]=si*e+co*g;
           m[p][l]=conj(m[l][p]);m[q][l]=conj(m[l][q]);
          }
          auto e=u[p][l],g=u[q][l]*conj(phase);
          u[p][l]=co*e-si*g;u[q][l]=si*e+co*g;
       }
       m[p][p]=a-s0*t;m[q][q]=b+s0*t;m[p][q]=m[q][p]=0;
     }
     if(largest<1.e-15)break;
   }
   for(int i=0;i<5;i++){
    Mode5& v=buf[5*j+i];
    v.val=m[i][i].real();
    for(int b=0;b<5;b++){
      Complex y=0.,w=0.;
      for(int a=0;a<5;a++){y+=u[i][a]*input[a][b];w+=u[i][a]*conj(u[b][a]);}
      maxerr=max(maxerr,max(abs(y-v.val*u[i][b]),abs(w-double(i==b))));
      v.projector[b]={u[i][b].real(),u[i][b].imag()};
    }
    if(!r&&!j&&abs(v.val)<1.e-14)v.val=0;
   }
 }
 cerr<<"eigen "<<r<<" residual "<<maxerr<<endl;assert(maxerr<1.e-11);
}
__global__ void convert(Config c,History a,int r,double2*x,double2*p){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=c.M*c.W)return;
 if(!r){x[i]={a.m[i],0.};p[i]={a.prev[i],0.};}
 else if(r==1){x[i]={a.u[i].x,a.u[i].y};p[i]={a.p[i].x,a.p[i].y};}
 else{x[i]={a.u[i].z,a.u[i].w};p[i]={a.p[i].z,a.p[i].w};}
}
__device__ void plusmul(double2&z,double2 x,double2 y){
 z.x+=x.x*y.x-x.y*y.y;z.y+=x.y*y.x+x.x*y.y;
}
__global__ void measure(Config c,Transfer f,int r,const Mode5*R,const double2*x,const double2*p,Spectrum*tmp){
 Spectrum out={};int i=blockIdx.x*256+threadIdx.x;
 if(i<c.M*c.W){
  int w=i/c.M;
  const auto& v=R[i%c.M];
  double k=pi*w/c.W;
  double l=v.val+4*(c.K*sq(sin(k))+c.H*sq(sin(5*k)));
  double a=1.,b=0.,cc=0.,d=1.;
  #pragma unroll
  for(int j=0;j<4;j++){
   double t=2.+.04*(f.f[j]-l),e=t*a-cc,g=t*b-d;
   cc=a;d=b;a=e;b=g;
  }
  double2 U={},P={};
  #pragma unroll
  for(int j=0;j<5;j++){
   plusmul(U,v.projector[j],x[(i/5)*5+j]);plusmul(P,v.projector[j],p[(i/5)*5+j]);
  }
  double ct=l==0?1.:.5*(a+d),st=sqrt((1.-ct)*(1.+ct));
  double ratio=l==0?1.:acos(ct)/st;
  double cr=l==0?1.:(d-a)/(2*b);
  double m2=sq(P.x-cr*U.x)+sq(P.y-cr*U.y)+sq(st/b)*(sq(U.x)+sq(U.y));
  out.v[l==0?1:0]=(r?.5:1.)*(-b)*ratio*m2/(8*double(c.M*c.W/5));
 }
 collect(out,tmp);
}
struct Detector {
 cufftHandle plan;
 Mode5 *V[3];double2*x,*p;Spectrum *temp,*out;
 void setup(Config c,int nb,int frames){
  int dims[2]={c.W,c.M/5};int N=c.M*c.W;
  FFT(cufftPlanMany(&plan,2,dims,dims,5,1,dims,5,1,CUFFT_Z2Z,5));
  for(auto t:{&x,&p})OK(cudaMalloc(t,sizeof(double2)*N));
  OK(cudaMalloc(&temp,sizeof(Spectrum)*nb));OK(cudaMalloc(&out,sizeof(Spectrum)*frames*3));
  vector<Mode5> host(c.M);
  for(int r=0;r<3;r++){
    eigen(c,r,host.data());OK(cudaMalloc(V+r,sizeof(Mode5)*c.M));OK(cudaMemcpy(V[r],host.data(),sizeof(Mode5)*c.M,cudaMemcpyHostToDevice));
  }
 }
 void observe(Config c,History a,Transfer f,int nb,int frame){
  for(int r=0;r<3;r++){
    if(r==1&&c.amp==0){OK(cudaMemset(out+frame*3+1,0,sizeof(Spectrum)));continue;}
    convert<<<nb,256>>>(c,a,r,x,p);
    FFT(cufftExecZ2Z(plan,x,x,CUFFT_FORWARD));FFT(cufftExecZ2Z(plan,p,p,CUFFT_FORWARD));
    measure<<<nb,256>>>(c,f,r,V[r],x,p,temp);
    collapse<<<1,256>>>(nb,temp,out+frame*3+r);
  }
 }
 void close(){
  FFT(cufftDestroy(plan));for(auto v:V)OK(cudaFree(v));
  OK(cudaFree(temp));OK(cudaFree(out));OK(cudaFree(x));OK(cudaFree(p));
 }
};
