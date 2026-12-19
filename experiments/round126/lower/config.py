from pathlib import Path
import sys,json
sys.path.insert(0,str(Path('../../round119/delayed').resolve()))
from cases import design,K,e,fp
amp0=json.loads(Path('../../round111/scale/matching.json').read_text())['amplitude']
keys=('main','blend','fold','isolated','sextic','off','reverse','large','halfsource','blendoff','blendreverse')
def params(key):
 n=1000 if key in ('fold','isolated') else 1280 if key=='large' else 1200
 g=0 if 'off' in key else -.001 if 'reverse' in key else .001
 return n,int(key!='isolated'),int('blend' in key),int('blend' in key or key=='sextic'),g,amp0*(.5 if key=='halfsource' else 1)
def trials(key):
 out=dict(reference=(60,1,1,0,5),upper=(60,1,1,1,5))
 if key in ('main','blend'):
  for upper in (0,1):
   label='upper' if upper else 'lower'
   for d in (56,64):out[label+str(d)]=(d,1,1,upper,5)
   for mode,name in ((0,'free'),(2,'neutral'),(3,'charged')):out[label+name]=(60,mode,1,upper,5)
  out['onlysource']=(60,1,0,0,5)
 return out
if __name__=='__main__':
 key=sys.argv[1]
 side,mir,blend,sextic,g,a=params(key)
 print(side,mir,blend,sextic)
 _,_,ar,ai,ac=design(1,False)
 _,_,br,bi,bc=design(2,False)
 args=[]
 for d,m,s,r,w in trials(key).values():
  _,_,re,im,_=design(2,r)
  args.extend([5*d,m,s,r,w,re,im])
 print(560,len(trials(key)),a,g,.01,ar,ai,br,bi,*ac,*bc,*args)
