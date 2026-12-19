from pathlib import Path
s=Path('../../round63/localgate/wave.cu').read_text()
s=s[:s.index('__global__ void makemap')]+Path('ring.cu').read_text()+s[s.index('__global__ void apply'):]
s=s[:s.index('__global__ void meter')]+Path('meter.cu').read_text()+s[s.index('__global__ void observe'):]
s=s.replace('dual,r2','dual,core,r2').replace('m.h=.2;','m.core=rate/100;m.h=.2;')
s=s.replace('scratch,2048*8','scratch,4096*8').replace('auto H=[&]()','double ext=0;auto H=[&]()').replace('double work[2048]','double work[4096]').replace('for(double x:work)sum+=x;','ext=0;for(int j=0;j<2048;j++){sum+=work[j];ext+=work[j+2048];}')
s=s.replace('double h0=H()', 'double xs=0,xg=0,xsa=0,xga=0,csa=0,cga=0;double h0=H()')
s=s.replace('%d %d %d %d\\n",h0','%d %d %d %d %.17g %.17g %.17g %.17g %.17g %.17g\\n",h0').replace('stat[2],stat[3]);','stat[2],stat[3],xs,xg,xsa,xga,csa,cga);')
s=s.replace('int R=abs(rate)*5;', 'int R=(rate%100)*5;')
s=s.replace('          if(!pilot)current=H();\n','').replace('          m.r2=r2;','          if(!pilot)current=H();\n          m.r2=r2;')
s=s.replace('double before=current;', 'double before=current,prev=ext;').replace('sw+=current-before;', 'xs+=ext-prev;xsa+=abs(ext-prev);csa+=abs((current-before)-(ext-prev));sw+=current-before;')
s=s.replace('              makemap<<<','              double prev=ext;\n              makemap<<<').replace('offset,rate<0,stats','offset,stats')
s=s.replace('gw+=change;','xg+=ext-prev;xga+=abs(ext-prev);cga+=abs(change-(ext-prev));gw+=change;')
Path('wave.cu').write_text(s)
p=Path('gpu.py');s=p.read_text()
s=s[:s.index('    for axis,mode')]+'''    for axis,mode in ((0,3612),(0,3608),(0,3600),(0,2412),(3,3612),(3,3608)):
'''+s[s.index('        for a,b'):]
p.write_text(s.replace('bond63','rings65'))
