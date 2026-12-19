from pathlib import Path
s=Path('sim.cu').read_text()
i=s.index('template<bool linear')
s=s[:i]+'''
__global__ void draw(const T*q,double*hist,int N,int B,int k) {
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i>=N*N*N)return;
 int x=i/(N*N),y=i/N%N,w=i%N;
 int a=x-N/2,b=y-N/2,c=w-N/2;
 int r2=a*a+b*b+c*c;
 if(abs(r2-B*B)>B)return;
 double val=0;
 for(int z=0;z<5;z++) val+=q[idx(x,y,z,w,N)];
 atomicAdd(hist+k,val*.2*sqrt(double(r2)));
 if(k==0)atomicAdd(hist+10000,1.);
}
__device__ inline T sampleR(const double*hist,T u,T r){
 if(u<0)return T(0);
 int i=int(u);T x=u-i;
 return T(((1-x)*hist[i]+x*hist[i+1])/(hist[10000]*r));
}
'''+s[i:]
s=s.replace('T dt,int first,int bc){','T dt,int first,int bc,const double*hist,int tick){')
s=s.replace(' if(!save&&fixed)return;', ''' T target=0,next=0,previous=0;
 if(rad>ro-width){
   T vtime=tick-(rad-(ro-24))/dt;
   next=sampleR(hist,vtime+1,rad);
   previous=sampleR(hist,vtime-1,rad);
   if(!fixed)target=(next-previous)/(2*dt*C(a));
 }''')
s=s.replace(' T delta=dt',' f-=sigma*target/shift;\n T delta=dt')
s=s.replace('if(fixed){pp[i]=0;return;}','''if(fixed){
    qq[i]=next;vv[i]=V(next);pp[i]=0;
    loss[i]-=.5*(next-previous)*f;return;}''').replace('dt*sigma*pavg*pavg','dt*sigma*pavg*(pavg-target)')
s=s.replace(' auto start=',' auto hist=alloc<double>(10001);CK(cudaMemset(hist,0,10001*sizeof(double)));\n auto start=')
s=s.replace('  bool sample=', '  draw<<<(N*N*N+255)/256,256>>>(q,hist,N,N/2-40,k);\n  bool sample=')
s=s.replace('width,damp,dt,k==0,bc)','width,damp,dt,k==0,bc,hist,k)')
Path('radial.cu').write_text(s)
