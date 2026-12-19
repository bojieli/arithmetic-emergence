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
 if(mode>=22)delay=unit(x,y,plate,phase+100)<eps;
 if(late!=delay)return;
 double delta=0;
 if((mode==1&&!plate)||(mode==2&&plate)||(mode>=3&&mode<=7)||(mode==10&&r))delta=u<.5?-eps:eps;
 if(mode==8||mode==9)delta=r==0?0:r<3?eps:-eps;
 if(mode==18)delta=eps*y/25.;
 if(mode==19||mode==20)delta=eps*sqrt(3.)*(2*u-1);
 if(mode==21)delta=eps;
 if(mode>=22)delta=mode==24?.01*sqrt(3.)*(2*u-1):(u<.5?-.01:.01);
 int k=plate?10*((z+5000-label*y)%5):2*((5*label*x+y+5000)%25);
 double a=delta==0?C[k]:C[k]*cos(delta)-S[k]*sin(delta);
 if(plate)q[i+(W/2-5)*D]+=.05*a;
 else q[i+(W/2+5)*D]+=.80*a*(((x+y+5)&1)?-1:1);
}
__global__ void step(const double*u,double*p,const double*drive,int*bad,int center,int tick,int elapsed){
 int R=elapsed<=4?max(5*tick,126-5*elapsed):5*tick;
 int j=blockIdx.x*256+threadIdx.x,sy=46+2*R,sx=10+2*R;
 if(j>=sx*sy*(3+2*R)*5)return;
 int w=j/(5*sy*sx)-R-1,y=j/5%sy-R-25,x=j/(5*sy)%sx-R-5,z=j%5;
 bool old=max(0,max(-5-x,x-4))+max(0,max(-25-y,y-20))+max(0,abs(w)-1)<=5*tick;
 bool broad=elapsed<=4&&(max(0,abs(x)-110)+max(0,abs(y)-125)+abs(w)<=5*(4-elapsed));
 if(!old&&!broad)return;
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
__device__ double sample(double v){return nearbyint(v*SCALE)/SCALE;}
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
 if(i<500)out[i]=sample(u[fold(CENTER+(i/5)%10-5)+m*fold(5*(i/50-5))]);
 if(i<2){
  double val=0;
  for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)for(int w=-1;w<=1;w++)for(int z=0;z<5;z++){
   val+=(x?1:2)*(y?1:2)*(w?1:2)*sample(u[fold(CENTER+2*i-1+x)+m*(fold(y)+m*fold(w))])/320.;
  }
  out[500+i]=val;
 }
}
constexpr int LP=X*Y,HORIZON=26,CHANNELS=3,NC=6*34+CHANNELS*HORIZON*6;
struct Stamp{double a,r,i;};
__global__ void capture(const double*u,Stamp*d,bool pre){
 int i=blockIdx.x*256+threadIdx.x;if(i>=LP)return;
 int x=i/Y-X/2,y=i%Y-Y/2;
 if(pre){
  d[i]={sample(u[fold(CENTER+x)+m*fold(y)]),0,0};return;
 }
 int pos=site(x,y,0,0);
 double base=sample(u[pos]),a=0,r=0,s=0;
 for(int j=0;j<5;j++){
    double z=sample(u[pos+j])-base;
    a+=z;r+=z*C[10*j];s-=z*S[10*j];
 }
 d[i]={base+.2*a,.4*r,.4*s};
}
__global__ void trigger(const double*out,double*sensor,int*times){
 if(threadIdx.x||blockIdx.x)return;
 int A0=-1,B0=-1;
 for(int t=0;t<34;t++){
   const double*row=out+t*502;
   double wr=0,wi=0,checker=0,span=0,change=0;
   for(int p=0;p<100;p++){
     int x=p%10-5,y=p/10-5;
     double mn=row[5*p],mx=mn,avg=0,prev=0;
     for(int k=0;k<5;k++){
       double z=row[5*p+k];mn=fmin(mn,z);mx=fmax(mx,z);avg+=z;
       if(t>=8)prev+=row[5*p+k-8*502];
       wr+=(z-row[5*p])*C[10*k]*C[10*(y+5)%50];
       wi-=(z-row[5*p])*C[10*k]*S[10*(y+5)%50];
     }
     checker+=(x+y)%2?-avg:avg;
     span=fmax(span,mx-mn);if(t>=8)change=fmax(change,.2*fabs(avg-prev));
   }
   if(t>=8&&A0<0&&change>.01)A0=t;
   if(t>=8&&B0<0&&span>.0005)B0=t;
   sensor[6*t]=wr/500;sensor[6*t+1]=wi/500;sensor[6*t+2]=row[500]-row[501];
   sensor[6*t+3]=checker/500;sensor[6*t+4]=span;sensor[6*t+5]=change;
 }
 times[0]=A0;times[1]=B0;
}
struct Datum{double a,w,r,i,inv,coef,cn;};
__device__ double beta(const double*sensor,int t){
 double U=fabs(sensor[6*((t+8)%8)+3]);
 double fp=.1*log(U*U)-.8;
 if(U<60)fp-=.2*1.9932388495541742*(U-B)/B;
 return 2+h*h*(fp-7.5);
}
__global__ void setup(const Stamp*planes,Stamp*v,Datum*info,const int*times,const double*sensor){
 int j=blockIdx.x*256+threadIdx.x;if(j>=LP*CHANNELS)return;
 int i=j%LP,x=i/Y-X/2,y=i%Y-Y/2,a=times[0],b=times[1],slot=j/LP;
 int rx=slot==0?110:slot==1?50:25,ry=slot==0?125:slot==1?70:45;
 Datum q{};
 if(abs(x)<=rx&&abs(y)<=ry){
  if(a>=8&&a<33){
    q.a=planes[LP*a+i].a-planes[LP*(a-8)+i].a;
    q.w=planes[LP*(a+1)+i].a-planes[LP*(a-7)+i].a-(beta(sensor,a-1)+beta(sensor,a))*q.a;
  }
  if(b>=8&&b<32){
    Stamp t=planes[LP*b+i],s=planes[LP*(b+2)+i];
    double e=beta(sensor,b-1),f=beta(sensor,b),g=beta(sensor,b+1);
    bool late=t.r*t.r+t.i*t.i<2.5e-7;
    double d=late?f+g:e*f+e*g+f*g-2+3.375*h*h*h*h;
    q.inv=1./d;q.coef=late?10*h*h:10*h*h*(e+f+g);
    q.cn=late?0.:75*h*h*h*h;
    q.r=s.r;q.i=s.i;
  }
 }
 v[j]={q.a,q.r*q.inv,q.i*q.inv};
 info[j]=q;
}
__global__ void separate(const Stamp*v,Stamp*w,const Datum*info){
 int j=blockIdx.x*256+threadIdx.x;if(j>=LP*CHANNELS)return;
 w[j]=info[j].cn?v[j]:Stamp{v[j].a,0.,0.};
}
__global__ void combine(const Stamp*x,const Stamp*hx,Stamp*y,const Datum*info){
 int j=blockIdx.x*256+threadIdx.x;if(j>=LP*CHANNELS)return;
 double b=info[j].coef;
 y[j]={x[j].a,b*x[j].r+75*h*h*h*h*hx[j].r,b*x[j].i+75*h*h*h*h*hx[j].i};
}
__global__ void iterate(Stamp*x,const Stamp*hx,const Datum*info){
 int j=blockIdx.x*256+threadIdx.x;if(j>=LP*CHANNELS)return;
 double p=info[j].inv;
 x[j].r=p*(info[j].r-hx[j].r);x[j].i=p*(info[j].i-hx[j].i);
}
__global__ void finish(Stamp*x,Stamp*y,const Stamp*ha,const Datum*info){
 int j=blockIdx.x*256+threadIdx.x;if(j>=LP*CHANNELS)return;
 int i=j%LP,opp=j-i+((X-i/Y)%X)*Y+(Y-i%Y)%Y;
 double delta=info[j].w-info[opp].w-10*h*h*(ha[j].a-ha[opp].a);
 bool late=!info[j].cn;
 y[j]={fabs(delta)>.0005?.5*delta:0.,late?x[j].r:0.,late?x[j].i:0.};
 if(late){x[j].r=0;x[j].i=0;}
}
__global__ void power(const Stamp*v,Stamp*w){
 int i=blockIdx.x*256+threadIdx.x;if(i>=LP*CHANNELS)return;
 int x=i/Y%X,y=i%Y;
 double a=0,r=0,s=0;
 for(int j=1;j<=5;j+=4)for(int d=-j;d<=j;d+=2*j){
   Stamp p=v[i+Y*(periodic(x+d,X)-x)],q=v[i+periodic(y+d,Y)-y];
   int k=10*((x*d+5000)%5);
   double coef=j==1?.05:.2;
   a+=coef*(p.a+q.a);
   r+=coef*(p.r+q.r*C[k]-q.i*S[k]);
   s+=coef*(p.i+q.r*S[k]+q.i*C[k]);
 }
 w[i]={a,r,s};
}
__global__ void moments(const Stamp*v,double*out,int k){
 int b=threadIdx.x;if(b>=CHANNELS)return;
 v+=b*LP;
 double a=0,r=0,s=0;
 for(int c=-1;c<=1;c+=2)for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)
    a-=c*(2-abs(x))*(2-abs(y))*v[(X/2+c+x)*Y+Y/2+y].a;
 for(int x=-5;x<5;x++)for(int j=-5;j<5;j++){
   double val=v[(X/2+x)*Y+Y/2+5*j].r;
   r+=val*C[10*(j+5)%50];s-=val*S[10*(j+5)%50];
 }
 out+=6*34+3*(b*HORIZON+k);
 out[0]=a/16;out[1]=r/200;out[2]=s/200;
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
 Stamp *capturebuf,*mat1,*mat2,*mat3,*mat4;Datum *info;int *times;double* sensor;
 OK(cudaMalloc(&capturebuf,34*LP*sizeof(Stamp)));
 OK(cudaMalloc(&info,LP*CHANNELS*sizeof(Datum)));
 for(auto d:{&mat1,&mat2,&mat3,&mat4})OK(cudaMalloc(d,CHANNELS*LP*sizeof(Stamp)));
 OK(cudaMalloc(&times,8));OK(cudaMalloc(&sensor,NC*8));vector<double>record(NC);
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
   history<<<4,128>>>(Q,out+502*j);capture<<<(LP+255)/256,256>>>(Q,capturebuf+LP*j,true);
  }
  for(int phase=0;phase<8;phase++){
   for(int center:{CENTER}){
    if(center==0&&n!=400)continue;
    for(int trial=1;trial+1<argc;trial+=2){
    int mode=atoi(argv[trial]);double eps=atof(argv[trial+1]);
    for(int ia=-1;ia<5;ia++)for(int ib=-1;ib<5;ib++){
     init<<<(K+255)/256,256>>>(Q,P,q,p,ib,center);
     for(int t=0;t<26-phase;t++){
      if(t<=1&&ib>=0)inject<<<(D+255)/256,256>>>(q,ib,phase,1,t,mode,eps);
      if(t>=2&&t<=3&&ia>=0)inject<<<(D+255)/256,256>>>(q,ia,phase,0,t-2,mode,eps);
      int left=25-phase-t,R=t<=4?max(5*left,126-5*t):5*left,sites=(10+2*R)*(46+2*R)*(3+2*R)*5;
      step<<<(sites+255)/256,256>>>(q,p,src,bad,center,left,t);swap(q,p);
      observe<<<4,128>>>(q,out+502*(t+8+phase));capture<<<(LP+255)/256,256>>>(q,capturebuf+LP*(t+8+phase),false);
     }
     trigger<<<1,1>>>(out,sensor,times);
     int blocks=(LP*CHANNELS+255)/256;
     setup<<<blocks,256>>>(capturebuf,mat1,info,times,sensor);
     for(int iter=0;iter<18;iter++){
       separate<<<blocks,256>>>(mat1,mat2,info);
       power<<<blocks,256>>>(mat2,mat3);
       combine<<<blocks,256>>>(mat1,mat3,mat2,info);
       power<<<blocks,256>>>(mat2,mat4);
       iterate<<<blocks,256>>>(mat1,mat4,info);
     }
     finish<<<blocks,256>>>(mat1,mat2,mat3,info);
     for(int k=0;k<HORIZON;k++){
        moments<<<1,32>>>(mat1,sensor,k);
        moments<<<1,32>>>(mat2,sensor+3*CHANNELS*HORIZON,k);
        if(k+1<HORIZON){
          power<<<blocks,256>>>(mat1,mat3);swap(mat1,mat3);
          power<<<blocks,256>>>(mat2,mat4);swap(mat2,mat4);
        }
     }
     OK(cudaMemcpy(record.data(),sensor,NC*8,cudaMemcpyDeviceToHost));
     int flag;OK(cudaMemcpy(&flag,bad,4,cudaMemcpyDeviceToHost));
     if(flag){fprintf(stderr,"guard %d phase %d a %d b %d\n",mode,phase,ia,ib);exit(9);}
     fwrite(record.data(),8,NC,stdout);
    }
    fflush(stdout);fprintf(stderr,"phase %d mode %d completed\n",phase,mode);
    }
   }
   rest<<<(L+255)/256,256>>>(Q,P,src,1.,bad);swap(P,Q);
   history<<<4,128>>>(Q,out+502*(8+phase));capture<<<(LP+255)/256,256>>>(Q,capturebuf+LP*(8+phase),true);
  }
 }
}
