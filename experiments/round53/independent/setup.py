from pathlib import Path
x=Path('slab.cu').read_text()
x=x[:x.index('  for(int j=0;j<N;j++)for(int l=0;')]+Path('init.inc').read_text()+x[x.index('  double *x,*z,*tmp;'):]
x=x.replace('G=1/sqrt(1-v*v/(c*c))','unused=0')
Path('kick.cu').write_text(x)
for stages,svals in [('discovery',[4,8]),('extension',[16])]:
 with open(stages+'.in','w') as f:
  for s in svals:
   for m in [5,25]:
    for v in [0,1.5,2.5,4,10,10.15,10.3,10.5,20,20.15,20.3,20.5]:
     print(m,s,5*s,120,240,v,.01,file=f)
