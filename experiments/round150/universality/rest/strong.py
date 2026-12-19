from pathlib import Path
import sys
sys.path.insert(0,str(Path('../../../round131/refined').resolve()))
sys.path.insert(1,str(Path("../../../round119/delayed").resolve()))
from config import *
if __name__=='__main__':
 key=sys.argv[1]
 side,mir,blend,ref,g,a=params(key)
 print(side,mir,blend,ref)
 _,_,ar,ai,ac=mode(1,False,ref)
 _,_,br,bi,bc=mode(2,False,ref)
 args=[]
 for m,r in trials(key).values():
  _,_,re,im,_=mode(2,r,ref)
  args.extend([150*ref,m,1,r,5,re,im])
 print(280*ref,len(trials(key)),a,.032,.01,ar,ai,br,bi,*ac,*bc,*args)
