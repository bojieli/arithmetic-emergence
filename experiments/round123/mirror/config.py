import sys
from pathlib import Path
sys.path.insert(0,str(Path('../../round119/delayed').resolve()))
from cases import a0,design
def rows(key):
 d={'intact':(1,255,0,1.)}
 if key=='main':
  d.update(empty=(0,255,0,1.),neutral=(2,255,0,1.),charged=(3,255,0,1.),source=(1,0,0,1.))
  for i in range(8):d['only'+str(i)]=(1,1<<i,0,1.)
  d.update(equal=(1,255,1,1.),rotated=(1,255,2,1.),half=(1,255,0,.5))
 return d
if __name__=='__main__':
 key=sys.argv[1]
 _,_,ar,ai,ac=design(1,True)
 _,_,br,bi,bc=design(2,False)
 r=rows(key)
 print(320,len(r),a0,.001 if key!='off' else 0,.01,ar,ai,br,bi,*ac,*bc,*[v for t in r.values() for v in t])
