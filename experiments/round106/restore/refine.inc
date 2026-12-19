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
