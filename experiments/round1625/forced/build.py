from pathlib import Path
root=Path('../../round1607/history')
for n in ['jobs.py','launch.py','fetch.py']:
 s=(root/n).read_text().replace('ae1596','ae1620').replace('ae1607','ae1625')
 if n=='launch.py':s=s.replace("'graph.h',","'graph.h','response.h','validate.cpp',")
 Path(n).write_text(s)
s=(root/'start.sh').read_text().replace('export TMPDIR=$PWD','export TMPDIR=$PWD\ng++ -std=c++17 -O2 validate.cpp -o validate\n./validate >validation.txt')
Path('start.sh').write_text(s)
s=(root/'coupling.cu').read_text()
s='#include "response.h"\n'+s
s=s.replace('  for(int t=0;t<5;t++){','''  if(blockIdx.y>=3){
   int base=i*125;
   double xj=x[base+j],aj=x[base+L+j]-xj,bj=x[base+2*L+j]-xj;
   for(int t=0;t<5;t++){
    int l=base+ids[t];
    double w=x[l];
    force+=(t?1.:-4.)*mixed_force(r,xj,aj,bj,u,w,x[l+L]-w,x[l+2*L]-w,x[k+ids[t]],blockIdx.y==3);
   }
   p[k+j]+=d*(acc+force);
   return;
  }
  for(int t=0;t<5;t++){''',1)
s=s.replace('for(int c=0;c<5;c++){\n    x[z+c*L]', 'for(int c=0;c<3;c++){\n    x[z+c*L]')
assert 'for(int c=0;c<3;c++)' in s
Path('coupling.cu').write_text(s)
