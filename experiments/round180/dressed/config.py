import sys,json
from pathlib import Path
sys.path.insert(0,str(Path('../../round119/delayed').resolve()))
from cases import K,fp,design
launches=json.loads(Path('../../round150/universality/motion/launches.json').read_text())
keys=('constant','local')
def params(key):
 assert key in keys
 return 600,1,.032,56,.05,.01
def trials(key,actual=False):
 rows=[]
 roots={}
 if True:
  for line in Path('../../round150/universality/spectral/spectral.log').read_text().splitlines():
   if line.startswith('calibration '):
    _,r,v,p,y=line.split()
    roots[int(r),float(v)]=float(p)
 for r in (1,2):
  for pct in [0,25,-25,50,-50]+([99] if key=='original' else []):
   z=launches[f'1/{r}/{pct}']
   speed=z['velocity']
   momentum=roots.get((r,speed),z['p'])
   for m in (0,1,2,4):
    for sign in (1,-1):
     rows.append((f'{r}/{pct}',(150,m,sign,int(pct==99),5,z['re'],z['im'],r,momentum,speed)))
 return rows
if __name__=='__main__':
 key=sys.argv[1]
 n,d,g,T,a,b=params(key)
 _,_,ar,ai,ac=design(1,False)
 _,_,br,bi,bc=design(2,False)
 rows=trials(key)
 print(600,0,1,1+int(key=='local'))
 print(T*5,len(rows),a,g,b,ar,ai,br,bi,*ac,*bc,*[q for _,row in rows for q in row])
