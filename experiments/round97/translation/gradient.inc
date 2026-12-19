__device__ double2 mode(const double *u,int a){
 double r=0,s=0;
 #pragma unroll
 for(int k=1;k<5;k++){
  double v=u[a+k]-u[a];r+=v*cos(2*pi*k/5);s-=v*sin(2*pi*k/5);
 }
 return make_double2(r,s);
}
__global__ void gradient(Config c,const double *u,int mid,Summary *out){
 int i=blockIdx.x*256+threadIdx.x;
 int xx=i%side-95,yy=i/side%side-95,ww=i/side/side-95;
 double sums[5]={};
 if(i<cellCount&&xx*xx+yy*yy<=95*95){
  int x=(xx+c.m)%c.m,y=(yy+c.m)%c.m,w=(ww+mid+c.n)%c.n;
  int a=5*((w*c.m+y)*c.m+x);
  auto z=mode(u,a);sums[4]=z.x*z.x+z.y*z.y;
  for(int j=0;j<2;j++){
   int d=j?5:1;
   auto b=mode(u,a+((w+d)%c.n-w)*c.m*c.m*5);
   sums[2*j]=-z.x*b.x-z.y*b.y;
   sums[2*j+1]=z.y*b.x-z.x*b.y;
  }
 }
 for(int k=0;k<5;k++){
  double v=reduce(sums[k]);if(!threadIdx.x)out[blockIdx.x].v[k]=v;
 }
}
