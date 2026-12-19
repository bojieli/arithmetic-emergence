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
jobs=[(8,1,a,b,1,1,.032,120,.15,1,19.5,k) for a,b in [(-1,-1),(1,3),(3,1),(4,4)]for k in [0,.0375,-.0375,.0875,-.0875]]
m.run(jobs,str(here/'data'))
