from pathlib import Path
import sys
sys.path.insert(0,str(Path('../../round119/delayed').resolve()))
from cases import cases,design
keys=('main','off','reverse','large','sign','halfsource','halfprobe')
def trials(key):
 out=dict(reference=(40,1,1,0,5))
 if key=='main':
  for d in (32,48,-32,-40,-48):out[str(d)]=(d,1,1,0,5)
  out.update(onlyprobe=(40,0,1,0,5),onlysource=(40,1,0,0,5),
       neutral=(40,2,1,0,5),charged=(40,3,1,0,5),
       upper=(40,1,1,1,5),upperneutral=(40,2,1,1,5),upperfree=(40,0,1,1,5))
  for width in (3,7.5,10):out['width'+str(width)]=(40,1,1,0,width)
 elif key in ('off','reverse','large'):out['upper']=(40,1,1,1,5)
 return out
if __name__=='__main__':
 key=sys.argv[1]
 n,T,a,g,b=cases[key]
 _,_,ar,ai,ac=design(1,True)
 _,_,br,bi,bc=design(2,False)
 args=[]
 for d,md,sgn,upper,width in trials(key).values():
  _,_,r,i,_=design(2,upper)
  args.extend([5*d,md,sgn,upper,width,r,i])
 print(n)
 print(T,len(trials(key)),a,g,b,ar,ai,br,bi,*ac,*bc,*args)
