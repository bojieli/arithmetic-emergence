from pathlib import Path
import json
data=json.loads(Path('predictions.json').read_text())[:4]
for c in data:c['d']=[-30,-24,24,30]
known=json.loads(Path('original.json').read_text())[2]
known['d']=[-30,-24,24,30]
keys=[dict(side=n,tiles=9 if n==500 else 7,**c) for n in [500,600,750] for c in data]+[dict(side=600,tiles=7,**known)]
Path('inputs.json').write_text(json.dumps(keys,indent=2)+'\n')
s=Path('base.cu').read_text().replace('n=600','n=SIDE').replace('NC=7;','NC=7,nw=n*TILES,VW=V*TILES,NBW=(VW+BS-1)/BS,channels=4;')
s=s.replace('b[k]=.25*output;','b[k+(w>H?(TILES-1)*V:0)]=.25*output;')
s=s.replace('int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;\n int x=k%M,y=k/M%n,w=k/M/n;\n double l=0.,lb=0.;','int k=blockIdx.x*BS+threadIdx.x;if(k>=VW)return;\n int x=k%M,y=k/M%n,w=k/M/n;\n double l=0.,lb=0.;')
s=s.replace('int j=neighbor(x,y,w,ax,jump(h));','int t=w+jump(h); t=t<0?t+nw:t>=nw?t-nw:t; int j=ax==2? k+M*n*(t-w):neighbor(x,y,w,ax,jump(h));')
s=s.replace('lb+=freeweight(h)*(b[k]-b[j]);','if(w<=H+5||w>=nw-H-5)lb+=freeweight(h)*(b[k]-b[j]);')
s=s.replace('void receive(','''void selectImage(const double*extended,double*s,int center,int ch){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int w=k/M/n,i=k%(M*n),pos=center+cent(wrap(w-center));
 double val=0.;
 #pragma unroll
 for(int image=-(TILES/2);image<=TILES/2;image++){
  int bin=image==0?0:image==-1?1:image==1?2:3;
  int target=pos-image*n;
  if(target<0)target+=nw;
  if(target>=nw)target-=nw;
  if(ch==bin)val+=extended[i+target*M*n];
 }
 s[k]=val;
}
__global__ void receive(''')
s=s.replace('const double*s,double fp){','const double*s,double fp,bool writeFree){').replace('prev[k]=2.*a-prev[k]+.04*(fp*a-l);\n prior[k]', 'if(writeFree)prev[k]=2.*a-prev[k]+.04*(fp*a-l);\n prior[k]')
s=s[:s.index(' Z*q=(Z*)alloc')]
s+=Path('main.inc').read_text()
Path('predict.cu').write_text(s)
