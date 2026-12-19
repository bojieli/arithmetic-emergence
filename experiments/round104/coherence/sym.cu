#include <cuda_runtime.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
constexpr double h=.19671567867310397,A=84.7944954564049,B=35.207678554106884;
constexpr int n=BOX,H=n/2,m=H+1,L=m*m*m,X=280,Y=320,W=270,D=X*Y*5,K=W*D,T=2448+24576-48;
#define OK(x) do{auto e=(x);if(e){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(2);}}while(0)
__constant__ double C[50],S[50];
__device__ int fold(int x){return x<0?-x:x>H?n-x:x;}
__device__ int wrap(int x){return (x+n)%n;}
__device__ double force(double s,int*bad){
 double a=copysign(fabs(s)>60.?A:B,s),e=s-a;
 if(fabs(e)>2)atomicExch(bad,1);
 return s*(.1*log(s*s)-1)-(fabs(a)<60.?1.9932388495541742*.1*e*e/a:0.);
}
__global__ void rest(const double*q,double*p,const double*d,double level,int*bad){
 int i=blockIdx.x*256+threadIdx.x;if(i>=L)return;
 int x=i%m,y=i/m%m,w=i/(m*m);
 double u=q[i],acc=force(u,bad),S0=0;
 for(int j=1;j<=5;j+=4){
  double v=0;
  for(int r=-j;r<=j;r+=2*j){
   v+=q[i+fold(x+r)-x]-u;
   v+=q[i+m*(fold(y+r)-y)]-u;
   v+=q[i+m*m*(fold(w+r)-w)]-u;
  }
  S0+=v*(j==1?.25:1.);
 }
 p[i]=2*u-p[i]+h*h*(S0+acc+level*d[i]);
}
__device__ int periodic(int x,int n){return x<0?x+n:x>=n?x-n:x;}
__device__ int site(int x,int y,int w,int z){
 return (w+W/2)*D+5*((x+X/2)*Y+(y+Y/2))+z;
}
__global__ void init(const double*Q,const double*P,double*q,double*p,int b,int center){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/D-W/2,y=i/5%Y-Y/2,x=i/(5*Y)%X-X/2,z=i%5;
 int j=fold(x+center)+m*(fold(y)+m*fold(w));
 p[i]=P[j];q[i]=Q[j];
}
__device__ double unit(int x,int y,int plate,int phase){
 unsigned z=(x+256)+512u*(y+256)+262144u*(2*phase+plate)+KEY;
 z^=z>>16;z*=0x7feb352du;z^=z>>15;z*=0x846ca68bu;z^=z>>16;
 return (z+.5)/4294967296.;
}
__global__ void inject(double*q,int label,int phase,int plate,int late,int mode,double eps){
 int i=blockIdx.x*256+threadIdx.x;if(i>=D)return;
 int y=i/5%Y-Y/2,x=i/(5*Y)-X/2,z=i%5;
 if(abs(x)>135||abs(y)>155)return;
 int r=(y+500)%5;
 double u=unit(x,y,plate,phase);
 bool stripe=(r==1||r==4);
 bool delay=plate==0?(mode==16&&u<eps)||(mode==17&&stripe):
          (mode==11)||((mode==12||mode==13)&&u<eps)||(mode==14&&stripe)||(mode==15&&r&&u<.5);
 bool pos=y>0||(y==0&&x>0);
 int sign=pos?1:-1;
 double pair=unit(x*sign,y*sign,plate,phase);
 if(mode==32||mode==33)delay=!plate&&pair<eps;
 if(mode==34)delay=plate&&pair<eps;
 if(mode==35)delay=plate?stripe:pair<eps;
 if(late!=delay)return;
 double delta=0;
 if((mode==1&&!plate)||(mode==2&&plate)||(mode>=3&&mode<=7)||(mode==10&&r))delta=u<.5?-eps:eps;
 if(mode==8||mode==9)delta=r==0?0:r<3?eps:-eps;
 if(mode==18)delta=eps*y/25.;
 if(mode==19||mode==20)delta=eps*sqrt(3.)*(2*u-1);
 if(mode==21)delta=eps;
 if(mode>=22&&mode<32){
  int j=(mode-22)%5;
  if((x||y)&&((!plate&&(j==0||j==1||j==4))||(plate&&j==2)))
      delta=(pair<.5?-eps:eps)*(j==1?1:sign);
  if(plate&&r&&(j==3||j==4))delta=unit(0,r,1,phase)<.5?-eps:eps;
 }
 int k=plate?10*((z+5000-label*y)%5):2*((5*label*x+y+5000)%25);
 double a=delta==0?C[k]:C[k]*cos(delta)-S[k]*sin(delta);
 if(plate)q[i+(W/2-5)*D]+=.05*a;
 else q[i+(W/2+5)*D]+=.80*a*(((x+y+5)&1)?-1:1);
}
__global__ void step(const double*u,double*p,const double*drive,int*bad,int center,int tick){
 int R=5*tick;
 int j=blockIdx.x*256+threadIdx.x,sy=46+2*R,sx=10+2*R;
 if(j>=sx*sy*(3+2*R)*5)return;
 int w=j/(5*sy*sx)-R-1,y=j/5%sy-R-25,x=j/(5*sy)%sx-R-5,z=j%5;
 if(max(0,max(-5-x,x-4))+max(0,max(-25-y,y-20))+max(0,abs(w)-1)>R)return;
 int i=site(x,y,w,z);
 x+=X/2;y+=Y/2;w+=W/2;
 double s=u[i],d=0;
 for(int r=-1;r<=1;r+=2){
  d+=.25*(u[i+5*Y*(periodic(x+r,X)-x)]-s);
  d+=.25*(u[i+5*(periodic(y+r,Y)-y)+(z+4000+r*x)%5-z]-s);
  d+=.25*(u[i+D*(periodic(w+r,W)-w)]-s);
  d+=u[i+5*Y*(periodic(x+5*r,X)-x)]-s;
  d+=u[i+5*(periodic(y+5*r,Y)-y)]-s;
  d+=u[i+D*(periodic(w+5*r,W)-w)]-s;
 }
 int xx=x-X/2,yy=y-Y/2,ww=w-W/2;
 int site=fold(xx+center)+m*(fold(yy)+m*fold(ww));
 p[i]=2*s-p[i]+h*h*(d+force(s,bad)+drive[site]);
}
__device__ double sample(double v){return nearbyint(v*16777216.)/16777216.;}
__global__ void observe(const double*u,double*out){
 int i=blockIdx.x*128+threadIdx.x;
 if(i<500)out[i]=sample(u[site((i/5)%10-5,5*(i/50-5),0,i%5)]);
 if(i<2){
  double val=0;
  for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)for(int w=-1;w<=1;w++)for(int z=0;z<5;z++){
   val+=(x?1:2)*(y?1:2)*(w?1:2)*sample(u[site(2*i-1+x,y,w,z)])/320.;
  }
  out[500+i]=val;
 }
}
__global__ void history(const double*u,double*out){
 int i=blockIdx.x*128+threadIdx.x;
 if(i<500)out[i]=sample(u[fold(100+(i/5)%10-5)+m*fold(5*(i/50-5))]);
 if(i<2){
  double val=0;
  for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)for(int w=-1;w<=1;w++)for(int z=0;z<5;z++){
   val+=(x?1:2)*(y?1:2)*(w?1:2)*sample(u[fold(100+2*i-1+x)+m*(fold(y)+m*fold(w))])/320.;
  }
  out[500+i]=val;
 }
}
int main(int argc,char**argv){
 double c[50],s[50];for(int i=0;i<50;i++){c[i]=cos(2*M_PI*i/50);s[i]=sin(2*M_PI*i/50);}
 OK(cudaMemcpyToSymbol(C,c,sizeof(c)));OK(cudaMemcpyToSymbol(S,s,sizeof(s)));
 int *bad;OK(cudaMalloc(&bad,4));
 double *P,*Q,*p,*q,*src,*out;
 for(double**v:{&P,&Q,&src})OK(cudaMalloc(v,8ULL*L));
 for(double**v:{&p,&q})OK(cudaMalloc(v,8ULL*K));
 vector<double>a(L),g(L),f(L),data(502*34);
 OK(cudaMalloc(&out,data.size()*8));double norm=0,shell=0;
 for(int i=0;i<L;i++){
  int x=i%m,y=i/m%m,w=i/(m*m),r=x*x+y*y+w*w;
  if(r<=1600)g[i]=exp(-.04*r/(2*1.6*1.6));
  if(140*140<r&&r<180*180)f[i]=pow(sin(M_PI*(sqrt(r)-140)/40),4);
  norm+=.008*g[i]*(x?2:1)*(y?2:1)*(w?2:1);
  shell+=.008*f[i]*(x?2:1)*(y?2:1)*(w?2:1);
 }
 for(int i=0;i<L;i++)g[i]=g[i]/norm-f[i]/shell;
 OK(cudaMemcpy(src,g.data(),L*8ULL,cudaMemcpyHostToDevice));
 for(int ppm:{OFFSET}){
  for(int i=0;i<L;i++)a[i]=((i%m+i/m%m+i/(m*m))%2?-A:A)*(1.+1e-6*ppm);
  for(double*v:{P,Q})OK(cudaMemcpy(v,a.data(),L*8ULL,cudaMemcpyHostToDevice));
  OK(cudaMemset(bad,0,4));
  for(int t=0;t<T;t++){
   double level=t>=2448?1:.5-.5*cos(M_PI*t/2448);
   rest<<<(L+255)/256,256>>>(Q,P,src,level,bad);swap(P,Q);
  }
  for(int j=0;j<8;j++){
   rest<<<(L+255)/256,256>>>(Q,P,src,1.,bad);swap(P,Q);
   history<<<4,128>>>(Q,out+502*j);
  }
  for(int phase=0;phase<8;phase++){
   for(int center:{100}){
    if(center==0&&n!=400)continue;
    for(int trial=1;trial+1<argc;trial+=2){
    int mode=atoi(argv[trial]);double eps=atof(argv[trial+1]);
    for(int ia=-1;ia<5;ia++)for(int ib=-1;ib<5;ib++){
     init<<<(K+255)/256,256>>>(Q,P,q,p,ib,center);
     for(int t=0;t<26-phase;t++){
      if(t<=1&&ib>=0)inject<<<(D+255)/256,256>>>(q,ib,phase,1,t,mode,eps);
      if(t>=2&&t<=3&&ia>=0)inject<<<(D+255)/256,256>>>(q,ia,phase,0,t-2,mode,eps);
      int left=25-phase-t,R=5*left,sites=(10+2*R)*(46+2*R)*(3+2*R)*5;
      step<<<(sites+255)/256,256>>>(q,p,src,bad,center,left);swap(q,p);
      observe<<<4,128>>>(q,out+502*(t+8+phase));
     }
     OK(cudaMemcpy(data.data(),out,data.size()*8,cudaMemcpyDeviceToHost));
     int flag;OK(cudaMemcpy(&flag,bad,4,cudaMemcpyDeviceToHost));
     if(flag){fprintf(stderr,"guard %d phase %d a %d b %d\n",mode,phase,ia,ib);exit(9);}
     if(mode==0)fwrite(data.data(),8,data.size(),stdout);
     else for(int t=0;t<34;t++){
        double* row=data.data()+502*t;
        double reduced[32]={};
        for(int i=0;i<100;i++){
          double sum=0; int k=i/10%5;
          for(int z=0;z<5;z++){double a=row[5*i+z];sum+=a;reduced[5*k+z]+=a;}
          for(int z=0;z<5;z++)reduced[25+k]+=fabs(5*row[5*i+z]-sum);
        }
        reduced[30]=row[500];reduced[31]=row[501];fwrite(reduced,8,32,stdout);
     }
    }
    fflush(stdout);fprintf(stderr,"phase %d mode %d completed\n",phase,mode);
    }
   }
   rest<<<(L+255)/256,256>>>(Q,P,src,1.,bad);swap(P,Q);
   history<<<4,128>>>(Q,out+502*(8+phase));
  }
 }
}
