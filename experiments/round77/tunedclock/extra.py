from launch import run
from run import *
import sys
def extra():
 tasks=[]
 for w in [11,4,14]:
  for r in (1,2):tasks.append(dict(**design(r,.2),amp=.2,m=360,n=800,steps=400,width=w))
 for r in (1,2):tasks.append(dict(**design(r,.2),amp=.2,m=480,n=1400,steps=800,width=11))
 return tasks
if __name__=='__main__':
 out=[]
 for i,c in enumerate(extra(),11):
  p=Path(f'packet{i}.txt')
  if '--generate' in sys.argv:run(i,c)
  if not p.exists():continue
  y=score(i,c)
  out.append(y)
  print(i,c['r'],c['width'],y['passes'],y['clock']['error'],y['energies']['remainder']['min_frac'],y['spread']['transverse']['growth'])
 if len(out)==8:Path('extra.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
