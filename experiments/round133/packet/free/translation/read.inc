struct Extra{double a[12];};
__device__ double translation_change(History a,History full,int r,int i,int ip,int im,double scale){
 V p=select(a.p[i],r),dp=minus2(select(full.p[i],r),p);
 V fp=select(full.u[ip],r),fm=select(full.u[im],r);
 V dzp=minus2(fp,select(a.u[ip],r)),dzm=minus2(fm,select(a.u[im],r));
 return scale*(dot2(minus2(dzp,dzm),p)+dot2(minus2(fp,fm),dp));
}
__global__ void translations(Config c,History probe,History src,History both,Extra*out){
 int i=blockIdx.x*256+threadIdx.x;
 Extra d={};
 if(i<c.M*c.W){
  int x=i%c.M;
  #pragma unroll
  for(int j=1;j<=4;j++){
   int ip=i-x+wrap(x+5*j,c.M),im=i-x+wrap(x-5*j,c.M);
   double v=.5*c.n/(j*c.h);
   d.a[3*j-3]=translation_change(probe,both,c.probe,i,ip,im,v);
   d.a[3*j-2]=translation_change(src,both,1-c.probe,i,ip,im,v);
   double f=both.m[ip]-both.m[im],a=probe.m[ip]-probe.m[im],b=src.m[ip]-src.m[im];
   d.a[3*j-1]=2*v*((f-a-b)*both.prev[i]+a*(both.prev[i]-probe.prev[i])+b*(both.prev[i]-src.prev[i]));
  }
 }
 for(int j=0;j<12;j++){
  double y=sumblock(d.a[j]);if(!threadIdx.x)out[blockIdx.x].a[j]=y;
 }
}
