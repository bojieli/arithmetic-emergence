from pathlib import Path
s=Path('../coast/coast.cu').read_text()
a=s.index('__global__ void incident');b=s.index('__global__ void seedprevious')
s=s[:a]+s[a:b].replace('8.4','6.4').replace('1.4','1.05')+s[b:]
s=s.replace('__global__ void signal(','''__global__ void point(Config r,const Z*u,Z*out,double g){
 int j=blockIdx.x*256+threadIdx.x;
 if(j<r.m)out[j]=(1./g)*u[j*r.m*r.m];
}
__global__ void signal(''')
s=s.replace('    series.write((char*)sig.data(),sizeof(Z)*m);','''    series.write((char*)sig.data(),sizeof(Z)*m);
    point<<<(m+255)/256,256>>>(r,u,sensor,g);
    OK(cudaMemcpy(hw.data(),sensor,16ULL*m,cudaMemcpyDeviceToHost));
    series.write((char*)hw.data(),sizeof(Z)*m);''')
Path('early.cu').write_text(s)
