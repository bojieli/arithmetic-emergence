struct Tags {Z* now[4];Z* prev[4];};
__global__ void collect(const double*q,const double*p,Tags tags,int phase){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 double x,y,w,h;harmonic(q,k,x,y);harmonic(p,k,w,h);
 for(int a=0;a<4;a++){
  int j=(a*phase)%4;
  double re=j==0?.5:j==2?-.5:0.,im=j==1?.5:j==3?-.5:0.;
  tags.now[a][k]=tags.now[a][k]+Z{re*x+im*y,re*y-im*x};
  tags.prev[a][k]=tags.prev[a][k]+Z{re*w+im*h,re*h-im*w};
 }
}
__global__ void measure(Tags initial,Tags final,double*partial){
 int k=blockIdx.x*BS+threadIdx.x;
 double d[NC]={};
 if(k<V){
  int x=k%M;
  for(int j=0;j<4;j++){
   d[j]=cross(initial.now[j][k],initial.prev[j][k])/.2;
   d[j+4]=cross(final.now[j][k],final.prev[j][k])/.2;
   d[j+8]=d[j+4]-d[j];
  }
  for(int i=0;i<NC;i++)d[i]*=x&&x<H?2.:1.;
 }
