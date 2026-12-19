from pathlib import Path
p=Path("move.cu")
a=p.read_text().replace('int main(','''#ifndef CPU
__global__ void detect(const double*a,const double*b,double*out,int nz,long n,int skip,int taps,double dt,bool initial){
 int k=blockIdx.x*blockDim.x+threadIdx.x;
 if(k>=taps)return;
 long j=blockIdx.y*nz+nz/2+(k-taps/2)*skip;
 double x=0,v=0,xx=0,vv=0;
 for(int q=0;q<125;q++,j+=n){
   double y=a[j],w=initial?b[j]:(y-b[j])/dt;
   x+=y;v+=w;xx+=y*y;vv+=w*w;
 }
 long l=2*(blockIdx.y*taps+k);
 out[l]=xx-x*x/125;out[l+1]=vv-v*v/125;
}
#endif
int main(''').replace(' for(int t=0;t<=T*stride;t++){',''' vector<double> vol(2L*min(nr,36)*ntap);
 double*buf;CK(cudaMalloc(&buf,vol.size()*8));
 for(int t=0;t<=T*stride;t++){''').replace('fwrite(line.data(),8,line.size(),stdout);','''fwrite(line.data(),8,line.size(),stdout);
      detect<<<dim3((ntap+255)/256,min(nr,36)),256>>>(a,b,buf,nz,n,skip,ntap,dt,!t);
      CK(cudaMemcpy(vol.data(),buf,vol.size()*8,cudaMemcpyDeviceToHost));
      fwrite(vol.data(),8,vol.size(),stdout);''')
p.write_text(a)
p=Path('reduce.py')
p.write_text(p.read_text().replace(' print(t,center',''' rr=2*np.arange(min(nr,36))[:,None]
 vol=np.frombuffer(src.read(16*len(rr)*taps),dtype='d').reshape(len(rr),taps,2)
 vol=vol*np.where(rr==0,.25,rr)[:,:,None]
 def centroid(R,scale):
  c=center
  w=vol[:,:,0]+scale*vol[:,:,1]/.407**2
  for i in range(6):
   r=np.hypot(rr,z-c)
   p=(w*np.clip(.5+(R-r)/4,0,1)).sum(0)
   c=(z*p).sum()/p.sum()
  return c,p.sum()
 extra=[v for scale in [1,0] for R in [40,55,65] for v in centroid(R,scale)]
 assert np.isfinite(extra).all()
 print(t,center''').replace('*measure(old))','*measure(old),*extra)'))
