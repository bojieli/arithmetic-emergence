__device__ void position(int i,int&x,int&y,int&w){
 int s=(i&2)?-1:1;
 x=s*(i<4?120:100);
 y=s*(i<4?0:200);
 w=(i&1)?-110:110;
}
__global__ void inject(const double*sq,const double*sp,double*q,double*p,int mode,int mask,double amp,double re,double im,int pattern){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%n,y=k/n%n,w=k/n/n;
 double ec=0,es=0;
 for(int i=0;i<8;i++)if(mask&(1<<i)){
  int xx,yy,ww;position(i,xx,yy,ww);
  int r2=radius2(wrap(x-xx),wrap(y-yy),wrap(w-ww));
  if(r2<75*75){
   double r=.04*sqrt(double(r2));
   double env=exp(-.5*r*r)*amp*probe[x%5]*(r>2.5?.5+.5*cos(2*M_PI*(r-2.5)):1.);
   double theta=pattern==1?0.:(i%4)*(M_PI/2)+(pattern==2?M_PI/4:0.);
   ec=env*cos(theta);es=env*sin(theta);
  }
 }
 double a=0,b=0;
 for(unsigned z=0;z<5;z++){a+=sq[k+z*V];b+=sp[k+z*V];}
 a*=.2;b*=.2;
 for(unsigned z=0;z<5;z++){
  unsigned i=k+z*V;
  double f=mode==0?0.:mode==1?sq[i]:mode==2?a:sq[i]-a;
  double g=mode==0?0.:mode==1?sp[i]:mode==2?b:sp[i]-b;
  double c=ec*co[z]-es*si[z],s=ec*si[z]+es*co[z];
  q[i]=f+c;p[i]=g+re*c-im*s;
 }
}
__device__ double sample(double v,int j){
 if(!j)return v;
 double s=j==1?16777216.:j==2?268435456.:4294967296.;
 return nearbyint(v*s)/s;
}
__global__ void measure(const double*q,double*out,double bg){
 int xx,yy,ww;position(blockIdx.x,xx,yy,ww);
 double value[8]={};
 for(int k=threadIdx.x;k<1331;k+=BS){
  int dx=k%11-5,dy=k/11%11-5,dw=k/121-5;
  if(dx*dx+dy*dy+dw*dw>25)continue;
  int x=wrap(xx+dx),y=wrap(yy+dy),w=wrap(ww+dw),i=x+n*(y+n*w);
  double u=(x+y+w)&1?-bg:bg;
  for(int s=0;s<4;s++){
   double base=sample(q[i]+(s?u:0.),s);
   for(unsigned z=1;z<5;z++){
    double v=(sample(q[i+z*V]+(s?u:0.),s)-base)*.2*probe[x%5];
    value[2*s]+=v*co[z];value[2*s+1]-=v*si[z];
   }
  }
 }
 __shared__ double tmp[8][BS/32];
 int lane=threadIdx.x%32,warp=threadIdx.x/32;
 for(int c=0;c<8;c++){
  double x=warpSum(value[c]);
  if(!lane)tmp[c][warp]=x;
 }
 __syncthreads();
 if(!warp)for(int c=0;c<8;c++){
  double x=warpSum(lane<BS/32?tmp[c][lane]:0.);
  if(!lane)out[8*blockIdx.x+c]=x;
 }
}
