from pathlib import Path
p=Path('init.py')
s=p.read_text().replace("Path('0_2.bin' if law=='tour' else '2_2.bin')","Path(law+'.bin')").replace("(1.45 if law=='tour' else c)","1.45")
p.write_text(s)
s=Path('../../round771/distances/move.cu').read_text()
i=s.index('int main(')
s=s[:i]+r'''
#ifndef CPU
__global__
#endif
void detect(const double *a,const double*b,long n,int nz,int j,int width,int np,double dt,double*out){
#ifdef CPU
 for(int l=0;l<np;l++){
#else
 int l=blockIdx.x*blockDim.x+threadIdx.x;
 if(l>=np)return;
#endif
 long id=(l/width)*nz+j+l%width;
 double pos=0,vel=0;
 for(int m=0;m<25;m++){
   double re=0,im=0,vr=0,vi=0;
   for(int k=0;k<5;k++){
     long p=id+(5*m+k)*n;
     double u=a[p],v=dt>0?(u-b[p])/dt:b[p];
     double co=cos(2.5132741228718345*k),si=sin(2.5132741228718345*k);
     re+=u*co;im+=u*si;vr+=v*co;vi+=v*si;
   }
   pos+=re*re+im*im;vel+=vr*vr+vi*vi;
 }
 out[l]=pos/625;out[np+l]=vel/625;
#ifdef CPU
 }
#endif
}
'''+s[i:]
i=s.index(' int out[3]');j=s.index('   if(t==T*stride)',i)
s=s[:i]+r''' int rows=1+lround(48/dr),np=rows*width;
 if(rows>=nr)return 7;
 int out[4]={count,T,width,rows};fwrite(out,4,4,stdout);
 vector<double> y(2*np);
#ifndef CPU
 double *raw; CK(cudaMalloc(&raw,8*y.size()));
#endif
 for(int t=0;t<=T*stride;t++){
   if(t%stride==0)for(int g=0;g<count;g++){
      int j=nz/2+(2*g-1)*lround(D/(2*h))-half;
      if(j<0||j+width>nz)return 7;
#ifdef CPU
      detect(a,b,n,nz,j,width,np,t?dt:0,y.data());
#else
      detect<<<(np+127)/128,128>>>(a,b,n,nz,j,width,np,t?dt:0,raw);
      CK(cudaMemcpy(y.data(),raw,8*y.size(),cudaMemcpyDeviceToHost));
#endif
      if(fwrite(y.data(),8,y.size(),stdout)!=y.size())return 8;
   }
'''+s[j:]
Path('move.cu').write_text(s)
