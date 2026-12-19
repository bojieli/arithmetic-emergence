from pathlib import Path
src=Path('../../round121/edgeprobe')
s=(src/'model.cu').read_text().replace('M=H+1','M=n')
s=s[:s.index('__device__ int fold(')]+'''__device__ int alongX(int x,int y,int w){return wrap(x)+n*(y+n*w);}
'''+s[s.index('__device__ int radius2'):]
s=s.replace('src[k]*(x&&x<H?2.:1.)','src[k]')
s=s[:s.index('__global__ void inject')]+Path('mirrors.inc').read_text()+s[s.index('double* alloc'):]
s=s.replace('double *partial=alloc(NC*MB),*output=alloc(41*NC);','double *output=alloc(41*64);').replace('vector<double> host(41*NC);','vector<double> host(41*64);')
s=s.replace('int center,mode,sign;', 'int mode,mask,pattern;double scale;')
s=s.replace('scanf("%d%d%d",&center,&mode,&sign)!=3','scanf("%d%d%d%lf",&mode,&mask,&pattern,&scale)!=4')
s=s.replace('sq,sp,q,p,center,mode,sign*b,br,bi','sq,sp,q,p,mode,mask,b*scale,br,bi,pattern')
s=s.replace('measure<<<MB,BS>>>(q,partial,center);\n   reduce<<<NC,BS>>>(partial,output+k*NC);','measure<<<8,BS>>>(q,output+k*64,U[(T+k)%8]);')
s=s.replace('trial %d %d %d\\n",center,mode,sign','trial %d %d %d %g\\n",mode,mask,pattern,scale')
s=s.replace(' int x=k%M;\n double v=warpSum(k<V?', ' double v=warpSum(k<V?').replace('H=n/2,M=n','M=n').replace(',MB=(151*151*151+BS-1)/BS,NC=11','')
Path('model.cu').write_text(s)
