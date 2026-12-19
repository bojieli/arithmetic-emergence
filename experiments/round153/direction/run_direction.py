import os,sys
from pathlib import Path
here=Path.cwd()
os.chdir('../../round143/delivery')
sys.path.insert(0,'.')
import run as m
s=m.source().replace('argc>12','argc>13').replace('wave=.10*sign','wave=atof(argv[12])')
s=s.replace('int span=21*5*d;', 'int span=833; if(abs(center-B)+span+2>=27.5/dt || span*dt<19.5+48*dt+dt)abort();')
assert 'span=833' in s
assert 'A=3.0*(' in s and 'D=3.0*(' in s
s=s.replace('A=3.0*(','A=3.0*atof(argv[13])*(').replace('D=3.0*(','D=3.0*atof(argv[14])*(').replace('argc>13','argc>15')
m.source=lambda:s
jobs=[(8,1,a,b,1,1,.032,120,.15,1,19.5,k,.5,1.5) for k in [-.075,.05,-.05,.1,-.1]for a,b in [(-1,-1),(0,4),(4,1),(3,2),(0,-1),(4,-1),(3,-1),(-1,4),(-1,1),(-1,2)]]
m.run(jobs,str(here/'data'))
