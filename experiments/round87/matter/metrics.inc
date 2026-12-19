__global__ void counter_moments(Config c,const double *u,Row *parts){
 int w=blockIdx.y,m=c.m;
 int j=blockIdx.x*256+threadIdx.x;
 Row result={};
 if(j<m*m){
  int x=j%m,y=j/m,dx=min(x,m-x),dy=min(y,m-y),a=5*(w*m*m+j);
  double rho2=.04*(dx*dx+dy*dy);
  double r=0.,im=0.,pair=0.;
  for(int k=0;k<5;k++){
   for(int l=0;l<k;l++){double d=u[a+k]-u[a+l];pair+=.2*d*d;}
   double d=u[a+k]-u[a];
   r+=d*cos(2*pi*k/5);im+=d*sin(2*pi*k/5);
  }
  result.f[0]=pair;
  result.f[1]=pair*pair;
  result.f[2]=pair*rho2;
  result.f[3]=rho2<=4*c.width*c.width+1.e-10?pair:0.;
  result.f[4]=.4*(r*r+im*im);
 }
 for(int k=0;k<5;k++){
  double val=reduce(result.f[k]);
  if(!threadIdx.x)parts[w*gridDim.x+blockIdx.x].f[k]=val;
 }
}
