import os,sys
from pathlib import Path
here=Path.cwd()
os.chdir('../../round143/delivery')
sys.path.insert(0,'.')
import run as m
s=m.source().replace('argc>12','argc>13').replace('wave=.10*sign','wave=atof(argv[12])')
s=s.replace('int span=21*5*d;', 'int span=833; if(abs(center-B)+span+2>=27.5/dt || span*dt<19.5+48*dt+dt)abort();')
assert 'span=833' in s
assert s.count('=3.0*(')==2
s=s.replace('=3.0*(','=3.0*atof(argv[13])*(').replace('argc>13','argc>14')
m.source=lambda:s
jobs=[(8,1,a,b,1,1,.032,120,.15,1,19.5,k,u) for k in [0,.0875] for u in [.5,.75,1,1.25,1.5]for a,b in [(2,-1),(-1,2),(2,2)]]+[(8,1,-1,-1,1,1,.032,120,.15,1,19.5,k,1) for k in [0,.0875]]
m.run(jobs,str(here/'data'))
