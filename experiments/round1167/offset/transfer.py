from evalz import *
import evalz
def run(grid):
 path,tag,k={1141:('space','axial',1),1142:('spatial','scaled',2),1147:('wide','wide',2),1150:('wide','wide',2)}[grid]
 raw=[np.load(('' if grid==1150 else '../../round1166/shared/')+str(grid)+'-'+name+'.npz') for name in ['rest',tag]]
 evalz.q=[a['q'] for a in raw]
 evalz.m=np.sqrt((2-2*np.cos(2*np.pi*k/5))/8)
 for name,a in zip(['rest',tag],evalz.q):
  x=np.load(f'../../round{grid}/{path}/compact/{name}-modes.npz')['nominal']
  assert np.max(abs(x[:,5*(k-1)]+1j*x[:,5*(k-1)+1]-a[:,36]))<1e-12
 for z,aligned in [(0,True),(3.3643224431138092,True),(2.7302774903077784,False)]:
  r=best(z,aligned,True)
  if not isinstance(r,dict):print(grid,z,'unusable');continue
  y=age(z,aligned)
  print(grid,z,aligned,'peak',r['worst'],r['i'],r['j'],'bad',r['bad'],'lo',r['low'],'hi',r['high'],'whole',1e6*((y[-1]-y[2000])/(T[-1]-T[2000])-1),'long',scan(y,T,3000)['worst'])
if __name__=='__main__':
 for g in sys.argv[1:]:run(int(g))
