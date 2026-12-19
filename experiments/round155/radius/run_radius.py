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
import json
archive=json.loads((here/'../../round153/direction/data.json').read_text())
speeds=[-.05,.05,-.1,.1]
paths=[next([x[4]for x in r]for j,r in archive if j[-3]==k and j[2:4]==[-1,-1]) for k in speeds]+[[0.]*401]
s='static const double ctrl[5][401]='+json.dumps(paths).replace('[','{').replace(']','}')+';\n'+s
extra="""
  for(double pos:{xpos,ctrl[atoi(argv[15])][tick/4]}){
    double mid=L/2+pos/dt; int left=floor(mid); double f=mid-left;
    for(int rad:{80,100,120,140,160}){
      Z z{};
      for(int j=-rad;j<=rad;++j)z+=(1-f)*R[left+j]+f*R[left+j+1];
      cout<<" "<<arg(z)<<" "<<abs(z)/(2*rad+1);
    }
  }
"""
s=s.replace('<<minimum<<endl;', '<<minimum;'+extra+'cout<<endl;').replace('argc>15','argc>16')
assert extra in s
m.source=lambda:s
def trial(j):
 r=[list(map(float,t.split()))for t in m.sp.check_output([m.exe,*map(str,j)],text=True).splitlines()]
 assert len(r)==401 and all(len(x)==86 for x in r)
 return j,r
m.trial=trial
jobs=[(8,1,-1,b,1,1,.032,120,.15,1,19.5,k,.5,1.5,i)for i,k in enumerate(speeds+[0]) for b in ([-1,4] if k else [-1])]
m.run(jobs,str(here/'data'))
