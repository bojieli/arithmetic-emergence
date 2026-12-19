from pathlib import Path
s=Path('parent.cu').read_text()
s=s.replace('gamma0=.032;','gamma0=.032,Kx=.1562399186263294/(d*d);').replace('if(x>n/2){x=n-x;y=-y;}','if(x>n/2)x=n-x;')
s=s[:s.index('__global__ void source')]+Path('src.cu').read_text()+s[s.index('__device__ double lap'):]
s=s.replace('return C*.5*a[i]-K*s-H*t;', '''double correction=0.;
 for(int j=-1;j<=1;j+=2)correction+=a[neighbor(i,x,y,w,1,j)]-a[neighbor(i,x,y,w,1,5*j)];
 return C*.5*a[i]-K*s-H*t+(K-Kx)*correction;''')
s=s[:s.index('__global__ void matter')]+Path('force.cu').read_text()+s[s.index('__global__ void neutral'):]
s=s.replace('point(x*d+(axis?0:b),y*d+(axis?b:0),w)','point(x*d+(axis?b:0),y*d+(axis?0:b),w)')
s=s.replace('__constant__ double wave[5],co[5],sn[5];','').replace('re,im,cell[5],cs[5],si[5];','re,im;')
s=s[:s.index(' for(int k=0;k<5;k++){if(scanf')]+s[s.index(' size_t avail,total;'):]
s=s.replace('48ULL*V+','32ULL*V+').replace('size_t(48ULL*V)','size_t(0)')
s=s[:s.index(' OK(cudaMemcpyToSymbol(co,')]+s[s.index(' int bad=0;'):]
s=s.replace('double2*u,*v;','')
s=s[:s.index(' OK(cudaMalloc(&u,')]+s[s.index(' OK(cudaMalloc(&S,'):]
s=s.replace(' source<<<NB,BS>>>(a,p,u,v,re,im);','')
s=s.replace('matter<<<(NF+BS-1)/BS,BS>>>(S,u,v,src,f,start);','force<<<(NF+BS-1)/BS,BS>>>(S,src);').replace('swap(a,p);swap(u,v);','swap(a,p);')
s=s[:s.index(' for(int t=0;t<prep;t++){step')]+Path('driver.cu').read_text()
Path('model.cu').write_text(s)
