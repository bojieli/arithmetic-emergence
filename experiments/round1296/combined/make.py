from pathlib import Path
import re
s='#include <random>\n'+Path('../../round1295/rotation/rotation.cu').read_text()
s=re.sub(r'\b25\b','125',s).replace('/50;','/250;')
for label in ('r0','r1','i0','i1'):s=s.replace(label+'[j]',label+'[j%25]')
s=s.replace('int X=j/5,Z=j%5;', 'int X=j/5%5,Z=j%5,Y=j/25;').replace('y[5*((X+1)%5)+Z]','y[25*Y+5*((X+1)%5)+Z]').replace('y[5*X+(Z+X)%5]','y[25*((Y+1)%5)+5*X+(Z+X)%5]')
s=s.replace(' vector<double>x(size),p(size);',''' vector<double>x(size),p(size);
 mt19937_64 rng(atoi(argv[6]));normal_distribution<double> normal;
 double dis[125],vel[125];
 for(int j=0;j<125;j++){dis[j]=normal(rng);vel[j]=.4*normal(rng);}
 for(int j=0;j<25;j++){
  double a=0,b=0;
  for(int y=0;y<5;y++){a+=dis[25*y+j];b+=vel[25*y+j];}
  for(int y=0;y<5;y++){dis[25*y+j]-=a/5;vel[25*y+j]-=b/5;}
 }''').replace('   x[t+125]=','   x[t]+=.01*r*F*dis[j];p[t]+=.01*r*F*vel[j];\n   x[t+125]=')
Path('combined.cu').write_text(s)
