from pathlib import Path
s=Path('../../round58/finite/test.cu').read_text()
first=s[:s.index('__global__ void slice')]
main=s[s.index('int main('):s.index(' int K=m*n*8')]
main=main.replace('3,7,27,52,102,122,182,242','182,197,212,227,242,257,272,287,302').replace('sizeof(Center)*9','sizeof(Center)*10').replace('Center cen[9]','Center cen[10]').replace('t<=242','t<=302').replace('pos<=8','pos<=9')
kernel=r'''
__global__ void gather(Graph g,const double*q,double4*dest,int j){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=g.m*g.h*g.n)return;
 double A=0,B=0;
 for(int k=0;k<5;k++){
   A+=q[i*5+k]*cos(TAU*k/5);
   B+=q[i*5+k]*sin(TAU*k/5);
 }
 double c=.2*cos(TAU*j/5),s=-.2*sin(TAU*j/5);
 double4 z=(j?dest[i]:make_double4(0,0,0,0));
 dest[i]=make_double4(z.x+A*c,z.y+A*s,z.z+B*c,z.w+B*s);
}
struct Totals { double a[10]; };
__global__ void measure(Graph g,const double4*joint,const double4*solo,Totals*dest,double W,double start){
 int i=blockIdx.x*256+threadIdx.x;
 double p[10]={};
 if(i<g.m*g.h*g.n){
  double4 a=joint[i],b=solo[i];
  double re=a.x-b.x,im=a.y-b.y,r=a.z-b.z,s=a.w-b.w;
  double v=re*re+im*im,z=v+r*r+s*s;
  int x=i%g.m,y=i/g.m%g.h,w=i/(g.m*g.h);
  double X=.2*remainder(double(x),double(g.m)),Y=.2*remainder(double(y),double(g.h));
  p[0]=z;if(!y)p[4]=v;
  for(int k=0;k<3;k++){
    double D=.2*remainder(w-((1-k)*W+k*start),double(g.n));
    if(X*X+Y*Y+D*D<=25){
     p[1+k]=z;
     if(!y){
      p[5+k]=v;
      if(k==0){p[8]=re;p[9]=im;}
     }
    }
  }
 }
 for(int j=0;j<10;j++){
   double z=sum256(p[j]);
   if(!threadIdx.x) atomicAdd(&dest->a[j],z);
 }
}
'''
tail=r'''
 double4 *records[2];Totals *gpu;
 for(int i=0;i<2;i++)CHECK(cudaMalloc(&records[i],9ULL*L*sizeof(double4)));
 CHECK(cudaMalloc(&gpu,9*sizeof(Totals)));
 for(int blank=0;blank<2;blank++)for(int a=0;a<5;a++)for(int b=-1;b<5;b++){
  int row=b<0?0:1;
  for(int phase=0;phase<5;phase++){
   if(blank){CHECK(cudaMemset(u,0,N*8ULL));CHECK(cudaMemset(p,0,N*8ULL));}
   else{CHECK(cudaMemcpy(u,U,N*8ULL,cudaMemcpyDeviceToDevice));CHECK(cudaMemcpy(p,P,N*8ULL,cudaMemcpyDeviceToDevice));}
   pos=0;
   for(int t=0;t<=302;t++){
    if((t==0&&b>=0)||t==2)addpulse<<<(N+255)/256,256>>>(g,u,cen[0].w,a,b,phase,t,R);
    if(t==times[pos]){gather<<<nb,256>>>(g,u,records[row]+pos*L,phase);pos++;}
    if(t<302){update<<<(N+255)/256,256>>>(g,u,p,N);swap(u,p);}
   }
  }
  if(b<0)continue;
  Totals sums[9];CHECK(cudaMemset(gpu,0,sizeof(sums)));
  for(int k=0;k<9;k++)measure<<<nb,256>>>(g,records[1]+k*L,records[0]+k*L,gpu+k,cen[k+1].w,cen[0].w);
  CHECK(cudaMemcpy(sums,gpu,sizeof(sums),cudaMemcpyDeviceToHost));
  for(int k=0;k<9;k++){
   printf("%d %d %d %d %d %.17g %.17g",m,blank,a,b,times[k]-2,cen[0].w,cen[k+1].w);
   for(double z:sums[k].a)printf(" %.17g",z);
   puts("");
  }
  fflush(stdout);
 }
}
'''
Path('volume.cu').write_text(first+kernel+main+tail)
