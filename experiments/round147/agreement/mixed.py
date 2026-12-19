from pathlib import Path
src=Path('../spectrum/waves.py').read_text()
exec(src[:src.index('m.source=lambda:')])
s=s.replace('if(kind==1)return cos(t+phi);','''if(kind==1||kind==2){
       double a=(sqrt(5.)-1)/4;
       double mean=cos(t+(kind-1)*tau/6);
       return mean+real(psi[ii(i,mod(w-B))]*polar(1.,phi+t))/sqrt((1+4*a*a)/5);
     }''')
assert 'double mean=cos' in s
m.source=lambda:s
from math import pi
jobs=[(8,1,2,2,1,1,g,120,.15,1,19.5,i,p)for i in [1,2]for p in (0,pi/3)for g in [0,.001,.032]]
m.run(jobs,str(here/'mix'))
