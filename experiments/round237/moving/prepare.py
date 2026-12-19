from pathlib import Path
s=Path('base.cu').read_text().replace('m1,m2,carrier','m1,m2,carrier,gauge')
s=s.replace('template<bool initial>\n__global__ void detector','''__device__ double inner(Z a,Z b){return a.x*b.x+a.y*b.y;}
__device__ Z gradx(const Z*u,int k,int x){
 return (DENS/(12.*STRETCH))*(8.*(u[k+fold(x+1)-x]-u[k+fold(x-1)-x])-(u[k+fold(x+2)-x]-u[k+fold(x-2)-x]));
}
template<bool initial,bool odd=false>
__global__ void detector''')
s=s.replace(' Z A=g[k],l={};',' if(odd&&(x==0||x==H)){prev[k]={};return;}\n Z A=g[k],l={};')
s=s.replace('for(int ax=0;ax<3;ax++)l=l+weight(t)*(g[neighbor(k,x,y,w,ax,step(t))]-A);','''for(int ax=0;ax<3;ax++){
   int xx=x+step(t);double sign=odd&&ax==0&&(xx<0||xx>H)?-1.:1.;
   l=l+weight(t)*(sign*g[neighbor(k,x,y,w,ax,step(t))]-A);
  }''')
s=s.replace(' Z F=P.alpha*(P.W*l-P.m2*A);',''' double z=P.gauge;Z a=grad(g,k,w);
 l=l+(2*z)*Z{-a.y,a.x}-(z*z)*A;
 Z F=P.alpha*(P.W*l-P.m2*A);''')
s=s.replace('Z p=grad(g,k,k/M/M);','Z p=gradx(g,k,k%M);')
s=s.replace('int j=neighbor(k,x,y,w,ax,step(t));a+=weight(t)*cross(g[k]-g[j],h[k]-h[j]);','''int j=neighbor(k,x,y,w,ax,step(t)),xx=x+step(t);
   double sign=ax==0&&(xx<0||xx>H)?-1.:1.;
   a+=weight(t)*cross(g[k]-g[j],h[k]-sign*h[j]);''')
s=s.replace(' double f=2*P.beta*dt*mult;', ''' if(x==0||x==H){i[k]=s[k]=0.;return;}
 double z=P.gauge;
 a+=2*z*z*cross(g[k],h[k])+2*z*(inner(grad(g,k,w),h[k])-inner(g[k],grad(h,k,w)));
 double f=2*P.beta*dt*mult;''')
s=s.replace('double*partial,int center)','double*partial,int center,int offset)')
s=s.replace('''  int j=k+M*M*(wrap(w-center)-w);
  double f=(x&&x<H?2.:1.)*(y&&y<H?2.:1.);''','''  int base=M*(y+M*wrap(w-offset));
  int p=cent(wrap(x-center)),q=cent(wrap(-x-center));
  double fp=p<0?-1.:1.,fq=q<0?-1.:1.;
  double ti=fp*i[base+abs(p)]+fq*i[base+abs(q)];
  double ts=fp*s[base+abs(p)]+fq*s[base+abs(q)];
  double f=(x&&x<H?1.:.5)*(y&&y<H?2.:1.);''')
s=s.replace('d[c]=v*i[j];d[c+6]=v*s[j];','d[c]=v*ti;d[c+6]=v*ts;')
s=s.replace('for(double&x:pars.nu)','''double amp,width,probe,mode;int offset,locations[2];
 if(scanf("%lf%lf%lf%lf%lf%d%d%d",&pars.gauge,&amp,&width,&probe,&mode,&offset,&locations[0],&locations[1])!=8)return 1;
 for(double&x:pars.nu)''')
s=s.replace('q,12.,.05/pow(double(STRETCH),1.5),phase','q,width,amp,phase').replace('g,5.,.01,0.','g,probe,.01,mode')
s=s.replace(' int locations[4]={-30,-24,24,30};','').replace('z=0;z<4;z++','z=0;z<2;z++').replace('locations[z]*DENS);','locations[z]*DENS,offset);')
s=s.replace('(readsteps+1)*4*NC','(readsteps+1)*2*NC').replace('(j*4+z)*NC','(j*2+z)*NC').replace('detector<false><<<NB,BS>>>(h,last,det);','detector<false,true><<<NB,BS>>>(h,last,det);')
Path('model.cu').write_text(s)
s=Path('base.py').read_text()
s=s[:s.index(' args=')]+''' args=[(c['k']-c['k0'])*c['L'],c['w'],c['a'],p['alpha'],p['beta'],p['W'],c['m1'],c['m2'],c['k0'],c['b0'],c['A'],c['ws'],c['wp'],(c['b']-c['b0'])*c['L'],c['offset'],*c['goals'].keys(),*p['nu'],*c['emission'][0],*c['emission'][1]]
'''+s[s.index(' script='):]
s=s.replace("{c['side']}","150").replace("c['scale']","c['D']").replace("c['dilation']","c['L']").replace(')*48*8',')*24*8')
Path('launch.py').write_text(s)
