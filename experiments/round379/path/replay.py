import subprocess as sp,sys,json
from pathlib import Path
r=int(sys.argv[1])
src=Path('vary.cu').read_text()
block=src[src.index('   measure<<<n2,'):src.index('   printf("%.10g"')]
extra=''
for name,center in [('energy','h.u[62]/h.u[10]'),('combined','h.u[61]/(h.u[30]+2*h.u[31])')]:
 extra+='   center='+center+';\n'+block.replace('extra',name)
assert block.count('Stat extra;')==1
src=src.replace(block,block+extra)
needle='printf("\\n");fflush(stdout);'
assert src.count(needle)==1
src=src.replace(needle,'for(int l=0;l<17;l++)printf(" %.14g",energy.u[l]);for(int l=0;l<17;l++)printf(" %.14g",combined.u[l]);'+needle)
Path('triple.cu').write_text(src)
sp.run(['/usr/local/cuda/bin/nvcc','-arch=native','-O3','triple.cu','-o','triple'],check=True)
for u,j in [(31,3),(22,3 if r==1 else 2),(0,0)]:
 name=f't{r}_12_250_{u}_{j}'
 args=json.loads(Path(name+'.json').read_text())['args']
 print(name,flush=True)
 with open(name+'.triple.tmp','w') as out:sp.run(['./triple',*map(str,args)],stdout=out,check=True,timeout=500)
 Path(name+'.triple.tmp').rename(name+'.triple')
