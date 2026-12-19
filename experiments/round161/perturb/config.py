from pathlib import Path
import sys,math
sys.path.insert(0,str(Path('../../round119/delayed').resolve()))
from cases import design,K,e,fp
keys=('full1','blend1','full2','blend2','off1','off2','full1single','blend1single','full1large','blend1large','full2large','blend2large','blend2half')
def params(key):
 assert key in keys
 ref=2 if '2' in key else 1
 return ref*(640 if 'large' in key else 600),int('single' not in key),int('blend' in key),ref,(0 if 'off' in key else .001),(.025 if 'half' in key else .05)
def mode(r,high,ref):
 l,_,_,_,cell=design(r,False)
 l/=ref**2
 if high:l=12*(1+K)-l
 u,t,v,w=1,0,0,1
 for i in range(4):
  g=2+.04*(fp(i)-l)
  u,t,v,w=g*u-v,g*t-w,u,t
 theta=math.acos(.5*(u+w))
 return l,theta/.8*ref,(math.cos(theta)-u)/t,-math.sin(theta)/t,cell
def trials(key):
 out={'lower':(1,0),'upper':(1,1)}
 if key in ('full1','full2','blend1','blend2'):
  for branch,high in (('lower',0),('upper',1)):
   out[branch+'free']=(0,high);out[branch+'neutral']=(2,high)
 return out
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
 print(280*ref,len(trials(key)),a,g,.01,ar,ai,br,bi,*ac,*bc,*args)
