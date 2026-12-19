import json,sys,math
from pathlib import Path
sys.path.insert(0,str(Path('../../round119/delayed').resolve()))
from cases import K,design
keys=('matched',)
def params(key):
 assert key in keys
 return 600,1,.032,56,.05,.01
def trials(key,actual=False):
 out=[]
 roots={}
 for line in Path('../../round150/universality/spectral/spectral.log').read_text().splitlines():
  if line.startswith('calibration '):
   _,r,v,p,y=line.split()
   roots[int(r),round(float(v)*100/math.sqrt(.04*(25+K)))]=float(p)
 if actual:
  log=[float(k.split()[-2]) for k in Path(key+'.log').read_text().splitlines() if k.startswith('trial ')]
 for r in (1,2):
  for pct in (0,25,-25,50,-50,65,-65):
   speed=math.sqrt(.04*(25+K))*pct/100
   p=roots.get((r,pct),math.copysign(.49 if r==1 else .55,pct))
   for mode in (0,1,2,4):
    for sign in (1,-1):
     out.append((f'{r}/{pct}',(150,mode,sign,0,5,0.,0.,r,log[len(out)] if actual else p,speed)))
 return out
if __name__=='__main__':
 key=sys.argv[1]
 n,d,g,T,a,b=params(key)
 _,_,ar,ai,ac=design(1,False)
 _,_,br,bi,bc=design(2,False)
 rows=trials(key)
 print(600,0,1,2)
 print(T*5,len(rows),a,g,b,ar,ai,br,bi,*ac,*bc,*[q for _,row in rows for q in row])
