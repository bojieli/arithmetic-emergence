#include <cuda_runtime.h>
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
#define OK(x) do{auto err=(x);if(err){fprintf(stderr,"%s\n",cudaGetErrorString(err));exit(1);}}while(0)
constexpr double pi=3.14159265358979323846;
__constant__ double C[5],S[5];
__device__ int id(int a,int b,int j){return a<0?(b<0?155:150+b):b<0?125+5*a+j:25*a+5*b+j;}
__global__ void evolve(int N,double* p,const double* q,int flat){
 int i=blockIdx.x*256+threadIdx.x,L=N*125;
 if(i>=156*L)return;
 int w=i/125%N,x=i/25%5,y=i/5%5,z=i%5,g=flat?0:x;
 int base=i-i%125;
 double t=q[i];
 double small=q[base+((x+1)%5*5+y)*5+z]+q[base+((x+4)%5*5+y)*5+z]
 +q[base+(x*5+(y+1)%5)*5+(z+g)%5]+q[base+(x*5+(y+4)%5)*5+(z+5-g)%5]+q[i+125-(w==N-1?L:0)]+q[i-125+(w==0?L:0)];
 double big=q[i+625-(w>=N-5?L:0)]+q[i-625+(w<5?L:0)];
 p[i]=1.82*t-p[i]+.01*small+.04*big+.004*t*log(fmax(t*t,1e-100));
}
__global__ void inject(int N,double*q,int t,double center,int prev,int phases){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=156*N*125)return;
 int w=i/125%N,k=i/(N*125),x=i/25%5,y=i/5%5,z=i%5;
 double d=remainder(.2*w-center,N*.2);
 double g=1/sqrt(1-.35*.35/1.01),co=g*(d+.35*.2*prev),proper=g*(-.2*prev-.35*d/1.01);
 if(fabs(d)>8)return;
 double omega=sqrt(1.1+(t==0?.25*1.03355201:0));
 int offset=t==0?phases%2:phases/2;
 double amp=.01*exp(-.05*co*co/1.01)*cos(omega*proper+pi*.5*offset);
 int a=k<150?(k<125?k/25:(k-125)/5):-1,b=k<125?k/5%5:k>=150&&k<155?k-150:-1;
 if((t==0&&b>=0)||(t==2&&a>=0))q[i]+=amp*C[t==0?(z+25-b*y)%5:(a*x+k%5)%5];
}
__global__ void sample(int N,const double*q,double2*out){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=25*N)return;
 int w=i%N,a=i/N/5,b=i/N%5,L=N*125;
 double re=0,im=0;
 for(int j=0;j<5;j++){
  double v=0;
  for(int x=0;x<5;x++)for(int z=0;z<5;z++){
   int l=w*125+x*25+z;
   v+=C[z]*(q[id(a,b,j)*L+l]-q[id(-1,b,j)*L+l]-q[id(a,-1,j)*L+l]+q[155*L+l]);
  }
  re+=C[j]*v*.2;im-=S[j]*v*.2;
 }
 out[i]=make_double2(re,im);
}
double f(double x){return x*(.1*log(max(1e-100,x*x))-1.1);}
double osc(double t){
 int n=int(abs(t)*256)+1;
 double x=1,v=0,h=t/n;
 while(n--){double a=f(x),b=f(x+h*v/2),c=f(x+h*v/2+h*h*a/4),d=f(x+h*v+h*h*b/2);
 x+=h*v+h*h*(a+b+c)/6;v+=h*(a+2*b+2*c+d)/6;}
 return x;
}
int main(int argc,char**argv){
 int N=atoi(argv[1]),L=N*125,K=156*L;
 double c[5],s[5];for(int i=0;i<5;i++){c[i]=cos(2*pi*i/5);s[i]=sin(2*pi*i/5);}
 OK(cudaMemcpyToSymbol(C,c,sizeof(c)));OK(cudaMemcpyToSymbol(S,s,sizeof(s)));
 vector<double> u(N),p(N),q(N);double v=.35,g=1/sqrt(1-v*v/1.01);
 for(int i=0;i<N;i++)for(int j=0;j<2;j++){double w=.2*remainder(i,N),t=-.2*j;
 (j?p:u)[i]=osc(g*(t-v*w/1.01))*exp(-.05*pow(g*(w-v*t),2)/1.01);}
 vector<double> P,U,center;
 for(int t=-300;t<=603;t++){
  if(!t){P=p;U=u;}
  double re=0,im=0;
  for(int i=0;i<N;i++){
   double a=u[i],b=u[(i+1)%N],d=u[(i+5)%N];
   q[i]=1.86*a-p[i]+.01*(b+u[(i+N-1)%N])+.04*(d+u[(i+N-5)%N])+.004*a*log(max(a*a,1e-100));
   double e=pow((q[i]-p[i])/.4,2)+.25*pow(b-a,2)+pow(d-a,2)+a*a*(1.1-.1*log(max(1e-100,a*a)));
   re+=cos(2*pi*i/N)*e;im+=sin(2*pi*i/N)*e;
  }
  if(t>=0)center.push_back(.2*N*atan2(im,re)/(2*pi));p.swap(u);u.swap(q);
 }
 double *d1,*d2;double2*result;OK(cudaMalloc(&d1,K*8));OK(cudaMalloc(&d2,K*8));OK(cudaMalloc(&result,16*25*N));
 vector<double> val(K);vector<double2> out(N*25);
 for(int ph=0;ph<4;ph++)for(int mode=0;mode<2;mode++){vector<double2> prior(N*25),prior2(N*25);
  for(int j=0;j<2;j++){
   for(int i=0;i<K;i++)val[i]=mode==1?0:(j?P:U)[i/125%N];
   OK(cudaMemcpy(j?d2:d1,val.data(),K*8,cudaMemcpyHostToDevice));
  }
  for(int t=0;t<=603;t++){
   if(t==0||t==2){inject<<<(K+255)/256,256>>>(N,d1,t,center[t],0,ph);inject<<<(K+255)/256,256>>>(N,d2,t,center[t],1,ph);}
   if(t>=181 && ((t-2)%5==0||(t-2)%5==1||(t-2)%5==4)){
    sample<<<(25*N+255)/256,256>>>(N,d1,result);
    OK(cudaMemcpy(out.data(),result,16*N*25,cudaMemcpyDeviceToHost));
    if((t-2)%5==1)for(int k=0;k<25;k++){
     double re=0,im=0,all=0,m[3]={},dr=0,di=0,dall=0,dm[3]={};
     for(int i=0;i<N;i++){
      int ix=k*N+i;
      auto h=prior[ix];double r=h.x*h.x+h.y*h.y;all+=r;
      double dx=(out[ix].x-prior2[ix].x)/.4,dy=(out[ix].y-prior2[ix].y)/.4,rr=dx*dx+dy*dy;dall+=rr;
      for(int a=0;a<3;a++)if(abs(remainder(.2*i-((1-a)*center[t-1]+a*center[0]),.2*N))<=5){
       m[a]+=r;dm[a]+=rr;if(!a){re+=h.x;im+=h.y;dr+=dx;di+=dy;}
      }
     }
     printf("%d %d %d %d %d %d",8,ph,mode,(t-3)/5,k/5,k%5);
     for(double x:{re,im,all,m[0],m[1],m[2],dr,di,dall,dm[0],dm[1],dm[2]})printf(" %.17g",x);
     puts("");
    }
    prior2.swap(prior);prior.swap(out);
    fflush(stdout);
   }
   if(t<603){evolve<<<(K+255)/256,256>>>(N,d2,d1,mode==2);swap(d1,d2);}
  }
 }
}
