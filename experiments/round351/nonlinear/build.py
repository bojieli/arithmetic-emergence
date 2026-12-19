from pathlib import Path
s=Path('parent.cu').read_text()
s=s[:s.index('__device__ double wave')]+'''__global__ void start(double*q,double*p,double A,int mode,double*out){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int w=i/25;if(w>SIDE/2)w-=SIDE;
 double x=.2*w/d,b=x/20.;
 double a=(i%25==0&&fabs(b)<1.)?A*exp(1.-1./(1.-b*b))*cos(mode*x):0.;
 for(size_t z=0;z<5;z++)q[z*V+i]=p[z*V+i]=z?0.:a;
}
'''+s[s.index('__global__ void meanq'):]
s=s.replace('if(!i)out[z]=v;', '''if(out){
   unsigned w=i/25;
   int plane=w==0?0:w==40*d?1:w==160*d?2:-1;
   if(plane>=0)out[125*plane+5*(i%25)+z]=v;
  }''')
s=s.replace('count=5*(160*d+1)','count=8*375')
s=s.replace('step<<<NB,BS>>>(q,p,a,s,F,gain,nl);finish<<<NB,BS>>>(p,F,out+5*(t+1));','''int u=t+1;
   int j=(u%(20*d)==0&&u<=80*d)?u/(20*d)-1:u==120*d?4:u==140*d?5:u==150*d?6:u==160*d?7:-1;
   step<<<NB,BS>>>(q,p,a,s,F,gain,nl);finish<<<NB,BS>>>(p,F,j>=0?out+375*j:nullptr);''')
assert 'out+5*' not in s
Path('model.cu').write_text(s)
