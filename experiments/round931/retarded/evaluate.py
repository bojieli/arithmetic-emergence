from blind import *
import sys
sys.path.insert(0,'../../round928/matrix')
from score import age
from os import chdir
cwd=Path.cwd()
errors=[]
for d in [240,300]:
 for s in ['weak','mixed','pure']:
  for r in ['mixed','pure']:
   pair=r[0]+s[0]
   if pair=='mw':continue
   z=np.load('../../round920/swap/wave1pilot1.0_0.125.npz' if pair=='mm' else f'../../round928/matrix/{pair}pilot1.0_0.125.npz')
   h=z['R'][:,list(z['D']).index(d),1,:1073]
   try:
    chdir('../../round928/matrix')
    a=age(pair,d,1)-age('w'+s[0],d,1)
   except FileNotFoundError:continue
   finally:chdir(cwd)
   u=np.arange(900,1073)
   b=np.polyfit(u,np.c_[(h[1]-h[0]-a)[u]*1e6,calc(d,s,r)[[0,-1]][:,u].T],1)[0]
   print(d,pair,b)
   errors.append(b[0]-b[1:])
if len(errors)==10:print('RMS linear retarded',np.mean(np.array(errors)**2,0)**.5)
