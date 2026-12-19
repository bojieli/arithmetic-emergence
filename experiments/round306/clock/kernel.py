from pathlib import Path
p=Path('../../round209/moving/blind/clock.cu')
s=p.read_text()
start=s.index('__global__ void screen')
s=s[:start]+'''
// One block per relative transverse site. All axial positions use the same prefix.
__global__ void prefix(Config r,const Z*u,const Z*p,const Z*S,Z*partial,double g,double gp,int ax,int ay,int az){
 __shared__ Z buf[1024];
 int rad=20*r.d,D=2*rad+1,idx=blockIdx.x;
 int x=idx%D-rad,y=idx/D-rad,w=threadIdx.x,m=r.m;
 int d2=rad*rad-x*x-y*y;
 if(d2<0){if(w<D)partial[w*D*D+idx]=Z{};return;}
 int edge=(int)sqrt((double)d2);
 int len=D+2*edge;
 Z value{};
 if(w<len){
    int z=w-rad-edge;
    int i=(((z+az+m)%m)*m+(y+ay+m)%m)*m+(x+ax+m)%m;
    auto sample=obs(r,i,u,p,S,g,gp);value=Z{sample.I,sample.Q};
 }
 buf[w]=value;__syncthreads();
 for(int j=1;j<len;j*=2){
   Z next=value;
   if(w>=j&&w<len)next=value+buf[w-j];
   __syncthreads();buf[w]=value=next;__syncthreads();
 }
 if(w<D)partial[w*D*D+idx]=buf[w+2*edge]-(w?buf[w-1]:Z{});
}
__global__ void ballsums(const Z*src,Z*dest,int nk){
 Z z{};
 for(int i=threadIdx.x;i<nk;i+=blockDim.x)z=z+src[blockIdx.x*nk+i];
 double x=reduce(z.x,false),y=reduce(z.y,false);
 if(!threadIdx.x)dest[blockIdx.x]=Z{x,y};
}
'''+s[start:]
s=s.replace(' vector<Z> hx(m),',' Z*scan;OK(cudaMalloc(&scan,16ULL*side*side*side));\n vector<Z> hx(m),')
s=s.replace('if(D*nball>nb*m||D>m)exit(12);','if(D>m||D>321)exit(12);')
a=s.index('           int4 origin4')
b=s.index('             archive.write((char*)w',a)
s=s[:a]+'''           int lanes=D<=256?512:1024;
           prefix<<<D*D,lanes>>>(r,u,p,S,scan,g,gp,ax,ay,az);
           ballsums<<<D,256>>>(scan,sensor,D*D);
           OK(cudaMemcpy(det.data(),sensor,16ULL*D,cudaMemcpyDeviceToHost));
           for(int a=0;a<D;a++){
             double w[]={det[a].x/total.y[0],det[a].y/total.y[1]};
'''+s[b:]
s=s.replace('__global__ void prefix(', '__global__ __launch_bounds__(1024) void prefix(')
Path('clock.cu').write_text(s)
