from pathlib import Path
root=Path('../../round945/impulse')
s=(root/'move.cu').read_text()
s=s.replace('int main(','''#ifndef CPU
__global__ void detect(const double*a,double*out,int nz,long n,int center,int taps,int skip){
 int k=blockIdx.x*blockDim.x+threadIdx.x;
 if(k>=taps)return;
 long j=blockIdx.y*nz+center+(k-taps/2)*skip;
 double power=0;
 for(int m=0;m<25;m++){
  double x=0,y=0;
  for(int q=0;q<5;q++,j+=n){
   x+=a[j]*cos(2.5132741228718345*q);
   y+=a[j]*sin(2.5132741228718345*q);
  }
  power+=x*x+y*y;
 }
 out[blockIdx.y*taps+k]=power/25;
}
#endif
int main(''')
s=s.replace(' for(int t=0;t<=T*stride;t++){',''' const int taps=241,rows=25;
 if(nr<rows || fabs(h-.04)>1.e-10 || dr!=2.)return 9;
 vector<double> vol(taps*rows);
#ifndef CPU
 double*buf;CK(cudaMalloc(&buf,8*vol.size()));
#endif
 for(int t=0;t<=T*stride;t++){''')
s=s.replace('return 8;', '''return 8;
      if(g==0){
#ifdef CPU
       for(int l=0;l<rows;l++)for(int k=0;k<taps;k++){
        long i=l*nz+j+10*k;
        double power=0;
        for(int m=0;m<25;m++){
         double x=0,y=0;
         for(int q=0;q<5;q++,i+=n){
          x+=a[i]*cos(2.5132741228718345*q);
          y+=a[i]*sin(2.5132741228718345*q);
         }
         power+=x*x+y*y;
        }
        vol[l*taps+k]=power/25;
       }
#else
       detect<<<dim3(1,rows),256>>>(a,buf,nz,n,j+half,taps,10);
       CK(cudaMemcpy(vol.data(),buf,8*vol.size(),cudaMemcpyDeviceToHost));
#endif
       if(fwrite(vol.data(),8,vol.size(),stdout)!=vol.size())return 10;
      }''')
Path('move.cu').write_text(s)
s=(root/'reduce.py').read_text()
s=s.replace('    old={}', '''    volume=[]
    old={}''').replace('            for R in (28.,36.,42.):','''            vol=np.frombuffer(src.read(8*25*241),dtype='d').reshape(25,241)
            assert np.allclose(vol[0],power[::10],atol=1.e-15,rtol=1.e-8)
            volume.append(vol.copy())
            for R in (28.,36.,42.):''').replace('    np.save(sys.argv[4]+".npy",saved)','    np.save(sys.argv[4]+".npy",saved)')
s+='\n'
s=s.replace('    assert not src.read(1)','    assert not src.read(1)\n    np.save(sys.argv[4]+".vol.npy",volume)')
Path('reduce.py').write_text(s)
