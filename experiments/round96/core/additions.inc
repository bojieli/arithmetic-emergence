__device__ double clip3(double a){double t=fmin(1.,fmax(0.,a));return t*t*t;}
__global__ void damp(Config c,double*u,double*p,double*B,int tick,int mode){
 int j=blockIdx.x*256+threadIdx.x;
 if(j>=c.m*c.m*c.n)return;
 int x=j%c.m,y=j/c.m%c.m,w=j/(c.m*c.m);
 int dx=min(x,c.m-x),dy=min(y,c.m-y);
 double r=.2*sqrt(double(dx*dx+dy*dy));
 double z=abs(.2*remainder(w+.2*tick,double(c.n)));
 double b=mode==3?clip3((r-40)/9)+clip3((z-70)/28):clip3((r-35)/13)+clip3((z-60)/32);
 bool cut=mode==2&&tick==3616;
 if(!b&&!cut)return;
 double m=exp(-2*b);
 if(cut)m*=.5+.5*cos(pi*fmin(1.,fmax(0.,fmax(r,z)/c.width-1.5)));
 if(m==1.)return;
 double sign=(x+y+w)%2?-1.:1.;
 double q0=B[tick+1]*sign,p0=B[tick]*sign;
 for(int k=5*j;k<5*j+5;k++){
   u[k]=q0+m*(u[k]-q0);p[k]=p0+m*(p[k]-p0);
 }
}
__global__ void torque(Config c,const double*u,double*out){
 int w=blockIdx.x;
 double total=0;
 for(int j=threadIdx.x;j<191*191;j+=256){
  int x=j%191-95,y=j/191-95;
  if(x*x+y*y>95*95)continue;
  int index=5*((w*c.m+(y+c.m)%c.m)*c.m+(x+c.m)%c.m);
  double r=0,im=0,fr=0,fi=0;
  double f0=acc(u[index],0.);
  #pragma unroll
  for(int k=1;k<5;k++){
    double a=cos(2*pi*k/5),b=sin(2*pi*k/5);
    double q=u[index+k],f=acc(q,0.);
    r+=a*(q-u[index]);im+=b*(q-u[index]);
    fr+=a*(f-f0);fi+=b*(f-f0);
  }
  total+=-.16*.2*(im*fr-r*fi);
 }
 double v=reduce(total);
 if(!threadIdx.x)out[w]=.008*v;
}
__global__ void profile(Config c,const double*u,int mid,double*out){
 int i=blockIdx.x,x0=(i%19)*10-95,y0=(i/19%19)*10-95,w0=(i/361)*10-95+mid;
 double total=0.;
 for(int j=threadIdx.x;j<1000;j+=256){
  int x=(x0+j%10+c.m)%c.m,y=(y0+j/10%10+c.m)%c.m,w=(w0+j/100+c.n)%c.n;
  int a=5*((w*c.m+y)*c.m+x);
  double sum=0,sum2=0;
  for(int k=1;k<5;k++){
   double d=u[a+k]-u[a];sum+=d;sum2+=d*d;
  }
  total+=sum2-.2*sum*sum;
 }
 double v=reduce(total);
 if(!threadIdx.x)out[i]=.008*v;
}
