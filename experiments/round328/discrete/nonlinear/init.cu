__device__ double wave(int w,double width,double k){
 double z=0.;
 for(int j=-1;j<=1;j++){
  double r=.2*w/d+120.*j;
  z+=exp(-.5*r*r/(width*width))*cos(k*r);
 }
 return z;
}
__global__ void start(double*q,double*p,double A,int mode,double*out){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int w=i/25;if(w>SIDE/2)w-=SIDE;
 double g=0,g6=0;
 if(i%25==0){
  g=wave(w,12.,mode==1?2.8:0.);
  g6=wave(w,6.,0.);
 }
 double a[5]={.45,.12,.20,.17,.06};
 for(size_t z=0;z<5;z++){
  double u=z==0?g:0.;
  if(mode==2)u=g*a[z];
  if(mode==3)u=g*.2;
  if(mode==4||mode==5){
   double h=mode==4?.05:.25;
   u=z==0?g*(1-h):z==1?h*g6:0.;
  }
  double du=mode==6&&z==0||mode==7&&z==1?.15*.2*g/d:0.;
  q[z*V+i]=A*u;p[z*V+i]=A*(u+du);
  if(i==0)out[z]=A*u;
 }
}
