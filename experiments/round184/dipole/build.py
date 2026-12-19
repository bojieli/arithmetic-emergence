from pathlib import Path
s=Path('../../round150/universality/transit/model.cu').read_text()
s=s.replace('M=H+1','M=n')
s=s[:s.index(' if(x>H)')] + ' return x+M*(wrap(y)+n*w);\n}\n__device__ int alongX(int x,int y,int w){return wrap(x)+M*(y+n*w);}\n'+s[s.index('__device__ int radius2'):]
s=s.replace('double im,bool taper','double im,bool taper,double shift').replace(' double d=.2*sqrt(double(radius2(x,y,w)))/width;',' double d=sqrt(.04*(cent(x)*cent(x)+cent(w)*cent(w))+square(.2*cent(y)-shift))/width;')
s=s.replace('*(x&&x<H?2.:1.)','')
s=s.replace(' int w=k/M/n;',' int w=k/M/n;').replace('double a=0.,b=0.;','v*=sin(2*M_PI*cent(k/M%n)/double(n));\n double a=0.,b=0.;')
s=s.replace('double*acc,int pos){','double*acc,int pos){\n int j=blockIdx.x,offset=(j%6+1)*20*(j<6?1:-1);').replace('spatial(x,y,pos)','spatial(x,y+offset,pos)').replace('*acc=a','acc[j]=a')
s=s.replace('int guard=0;', 'double shift;if(scanf("%lf",&shift)!=1)return 1;\n int guard=0;').replace('12.*REF,ar,ai,true)','12.*REF,ar,ai,true,shift)')
s=s.replace('alloc(301)','alloc(301*12)').replace('host(301)','host(301*12)').replace('record<<<1,BS>>>(q,output+k,center)','record<<<12,BS>>>(q,output+k*12,center)')
Path('model.cu').write_text(s)
