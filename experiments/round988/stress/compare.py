from checkB import *
def measure(tag,h,dt,T=1600,R=300):
 path=Path(f'{tag}_{h}_{dt}_1600.npy')
 ref=np.load(path)
 moment=np.load('B'+str(path))[:,:,:2]
 en=launchenergy(tag,.2)
 shell=None if dt==.04 else f'charge{tag}_{h}_{dt}.npz'
 def integ(x):
  return simpson(np.concatenate([np.zeros_like(x[:1]),x[:round(T/.4)]]),dx=.4,axis=0).T
 I,_,S,M,*_=integ(ref)
 B,Bm=integ(moment)
 Y=end(tag,T,R,shell=shell)
 Z,L=tail(tag,T,R,shell=shell)
 return np.column_stack([I+S+Z-en,I+B+Y-en,I+L-en,S+Z-L,B+Y-L,S-M,M+Z-L,B-Bm,Bm+Y-L])*1e6/en
if __name__=='__main__':
 for h,dt in [(.5,.04),(.5,.02),(.2,.02)]:
  if not all(Path(f'B{q}_{h}_{dt}_1600.npy').exists() for q in ['weak','mixed','pure']):continue
  for tag in ['weak','mixed','pure']:
   x=measure(tag,h,dt)
   print(tag,h,dt,'stress closure, moment closure, I+L−E, S−L, B−L, Sother, Smean−L, Bother, Bmean−L')
   print(x.round(3))
   for T,R in [(1200,300),(1600,250),(1600,200)]:
    print(T,R,'max change',np.max(abs(x-measure(tag,h,dt,T,R)),axis=0).round(4))
