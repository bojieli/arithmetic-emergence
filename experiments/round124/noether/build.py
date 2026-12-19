from pathlib import Path
base=Path('../../round121/edgeprobe')
s=(base/'model.cu').read_text().replace('int mode,double amp,double re,double im){','int mode,double amp,double re,double im,double width,bool upper){')
s=s.replace('double r=.04*sqrt(double(radius2(x,y,wrap(w-d))))','double r=(.2/width)*sqrt(double(radius2(x,y,wrap(w-d))))')
s=s.replace(' double a=0,b=0;\n for(unsigned z=0;z<5;z++){a+=sq',' if(upper&&((x+y+w)&1))env=-env;\n double a=0,b=0;\n for(unsigned z=0;z<5;z++){a+=sq')
s=s[:s.index('__global__ void measure')]+Path('current.inc').read_text()+s[s.index(' __shared__ double tmp[NC]'):]
s=s.replace('MB','NB').replace(',NB=(151*151*151+BS-1)/BS','')
s=s.replace('41*NC','42*NC')
s=s.replace(' auto advance=', ' int center;\n auto advance=')
s=s.replace('  nonlinear<<<NB,BS>>>','''  if(t>=T){
   measure<<<NB,BS>>>(q,p,S,partial,center,gamma);
   reduce<<<NC,BS>>>(partial,output+(t-T)*NC);
   if(t==T+41)return;
  }
  nonlinear<<<NB,BS>>>''')
start=s.index('  int center,mode,sign;')
end=s.index('  OK(cudaMemcpy(host.data()',start)
s=s[:start]+'''  int mode,sign,upper;
  double width,real0,imag0;
  if(scanf("%d%d%d%d%lf%lf%lf",&center,&mode,&sign,&upper,&width,&real0,&imag0)!=7)return 1;
  inject<<<NB,BS>>>(sq,sp,q,p,center,mode,sign*b,real0,imag0,width,upper);
  for(int k=0;k<=41;k++)advance(T+k);
  OK(cudaMemcpyFromSymbol(&guard,bad,4));
  if(guard)return 7;
'''+s[end:]
s=s.replace('trial %d %d %d\\n",center,mode,sign','trial %d %d %d %d %g\\n",center,mode,sign,upper,width')
Path('model.cu').write_text(s)
