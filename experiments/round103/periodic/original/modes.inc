struct Modes{double v[6];};
__device__ double2 harmonic2(const double*u,int a){
 double r=0,i=0;
 #pragma unroll
 for(int k=1;k<5;k++){
   double d=.4*(u[a+k]-u[a]);
   r+=d*cos(4*pi*k/5);i-=d*sin(4*pi*k/5);
 }
 return make_double2(r,i);
}
__global__ void modes(Config c,const double*u,const double*p,Modes*out){
 int m=c.m,w=blockIdx.x;
 Modes s={};
 for(int j=threadIdx.x;j<m*m;j+=256){
  int x=j%m,y=j/m,dx=min(x,m-x),dy=min(y,m-y);
  int a=5*(w*m*m+j),b=5*(((w+1)%c.n)*m*m+j);
  auto z=harmonic2(u,a),q=harmonic2(p,a);
  double M=2.5*(z.x*z.x+z.y*z.y);
  double J=(z.x*q.y-z.y*q.x)/dt;
  s.v[0]+=M;s.v[1]+=J;
  if(dx*dx+dy*dy<=95*95){
   auto h=harmonic2(u,b);
   s.v[2]+=M;s.v[3]+=J;
   s.v[4]-=z.x*h.x+z.y*h.y;s.v[5]-=z.x*h.y-z.y*h.x;
  }
 }
 for(int j=0;j<6;j++){
  double v=reduce(s.v[j]);if(!threadIdx.x)out[w].v[j]=v;
 }
}
