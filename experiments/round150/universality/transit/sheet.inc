__global__ void sheet(const double*sq,const double*sp,double*q,double*p,int offset,int mode,double amp){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int w=k/M/n;
 double s=fabs(cent(wrap(w+offset))/15.);
 double v=s>=3?0.:amp*exp(-.5*s*s)*(s>2.5?.5+.5*cos(2*M_PI*(s-2.5)):1.);
 double a=0.,b=0.;
 for(unsigned z=0;z<5;z++){a+=sq[k+z*V];b+=sp[k+z*V];}
 a*=.2;b*=.2;
 for(unsigned z=0;z<5;z++){
  unsigned i=k+z*V;
  double u=mode==0?0.:mode==1?sq[i]:mode==2?a:mode==3?sq[i]-a:mode==4?.0001:-.0001;
  double r=mode==0?0.:mode==1?sp[i]:mode==2?b:mode==3?sp[i]-b:mode==4?.0001:-.0001;
  q[i]=u+v;p[i]=r+v;
 }
}
__global__ void record(const double*q,double*acc,int pos){
 double a=0.;
 for(int i=threadIdx.x;i<21*21;i+=BS){
  int x=i%21-10,y=i/21-10;
  if(x*x+y*y>100)continue;
  unsigned k=spatial(x,y,pos);
  double f=0.;
  for(unsigned z=0;z<5;z++)f+=q[k+z*V];
  a+=.2*f/317.;
 }
 a=warpSum(a);
 __shared__ double tmp[BS/32];
 int lane=threadIdx.x%32,g=threadIdx.x/32;
 if(!lane)tmp[g]=a;
 __syncthreads();
 if(!g){a=warpSum(lane<BS/32?tmp[lane]:0.);if(!lane)*acc=a;}
}
