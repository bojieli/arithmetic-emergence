from pathlib import Path
s=Path('../../round59/volume/volume.cu').read_text()
s=s.replace('int main(int argc',r'''
__global__ void intervene(Graph g,double*u,double*p,const double*base,const double*prev,double W,int keepInside){
 int i=blockIdx.x*256+threadIdx.x;if(i>=g.m*g.h*g.n*5)return;
 double x=.2*remainder(double(i/5%g.m),double(g.m)),y=.2*remainder(double(i/(5*g.m)%g.h),double(g.h)),w=.2*remainder(i/(5*g.m*g.h)-W,double(g.n));
 double r=sqrt(x*x+y*y+w*w),h=(r<=4?1:r>=6?0:.5+.5*cos(TAU*(r-4)/4));
 if(!keepInside)h=1-h;
 u[i]=base[i]+h*(u[i]-base[i]);p[i]=prev[i]+h*(p[i]-prev[i]);
}
int main(int argc''')
s=s.replace(' int pos=0;', ''' double *refU,*refP;CHECK(cudaMalloc(&refU,8ULL*N));CHECK(cudaMalloc(&refP,8ULL*N));
 int pos=0;''',1)
s=s.replace('  if(t==0){CHECK(cudaMemcpy(U','  if(t==182){CHECK(cudaMemcpy(refU,u,N*8ULL,cudaMemcpyDeviceToDevice));CHECK(cudaMemcpy(refP,p,N*8ULL,cudaMemcpyDeviceToDevice));}\n  if(t==0){CHECK(cudaMemcpy(U',1)
s=s.replace('if(blank){CHECK(cudaMemset(u','if(false){CHECK(cudaMemset(u')
s=s.replace('    if(t==times[pos]){gather','    if(t==182)intervene<<<(N+255)/256,256>>>(g,u,p,refU,refP,cen[1].w,blank==0);\n    if(t==times[pos]){gather')
assert s.count('refU')==4
Path('volume.cu').write_text(s)
