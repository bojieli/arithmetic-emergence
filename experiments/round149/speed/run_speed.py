import os,sys
from pathlib import Path
here=Path.cwd()
os.chdir('../../round143/delivery')
sys.path.insert(0,'.')
import run as m
s=m.source().replace('argc>12','argc>13').replace('wave=.10*sign','wave=atof(argv[12])')
s=s.replace('int span=21*5*d;', 'int span=833; if(abs(center-B)+span+2>=27.5/dt || span*dt<19.5+48*dt+dt)abort();')
assert 'span=833' in s
m.source=lambda:s
jobs=[(8,1,a,a,1,1,g,120,.15,1,19.5,k)for g in [.032,0]for a in [-1,2]for k in [0,.025,-.025,.05,-.05,.075,-.075,.1,-.1,.11,-.11]]
m.run(jobs,str(here/'data'))
