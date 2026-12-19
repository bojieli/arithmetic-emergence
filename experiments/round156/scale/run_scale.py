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
s=s.replace('d!=8','(d!=8&&d!=16)').replace('int span=833','int span=833*(d/8)').replace('48*dt','48*(d/8)*dt').replace('center+j+h][i]','center+j+h*(d/8)][i]')
assert 'center+j+h*(d/8)' in s
extra="""
  for(int rad:{0,10*d,25*d/2,15*d,35*d/2,20*d}){
    Z z{};
    for(int j=-rad;j<=rad;++j)z+=(1-frac)*R[ix+j]+frac*R[ix+j+1];
    cout<<" "<<arg(z)<<" "<<abs(z)/(2*rad+1);
  }
"""
s=s.replace('<<minimum<<endl;', '<<minimum;'+extra+'cout<<endl;')
m.source=lambda:s
def trial(j):
 r=[list(map(float,t.split()))for t in m.sp.check_output([m.exe,*map(str,j)],text=True).splitlines()]
 assert len(r)==401 and all(len(x)==78 for x in r)
 return j,r
m.trial=trial
for d,L in [(8,180),(16,120)]:
 jobs=[(d,1,-1,b,1,1,.032,L,.15,1,19.5,k,.5,1.5)for k in [0,.05,-.05,.10,-.10]for b in ([-1,4] if k else [-1])]
 m.run(jobs,str(here/f'data{d}'))
