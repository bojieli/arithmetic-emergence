import compare
from predict import *
def combos():
 for r in [.8,1.25]:
  for a in [.0625,.125,.25,.5]:yield r,a
def pairs():
 for r in [1,.8,1.25]:
  for a in [.0625,.125,.25,.5]:
   for s in [1,-1]:
    if a*s!=.0625:yield r,a*s
def solve(key):
 r,a=key
 p=Path(f'holdout/0.125_4_{a}_{r}.npz')
 if p.exists():return
 z=np.loadtxt(subprocess.check_output(['./wave',*map(str,[1,12,1,.125,4,0,128,96,a,1,r])]).splitlines())
 assert z.shape==((1409 if r==1 else 1025),20) and np.isfinite(z).all()
 np.savez_compressed(p,q=z)
 print(p,flush=True)
def split(x,y):return {'pos':x,'neg':y,'odd':(x-y)/2,'even':(x+y)/2}
def forecast():
 out=[]
 for r,a in combos():
  p,q=[predict(3,4,r,s*a)[1]['all'] for s in [1,-1]]
  for name,x in split(p,q).items():out.append(dict(r=r,a=a,key=name,**stat(r,184,x)))
 save('blind',out)
if __name__=='__main__':
 if 'solve' in sys.argv:
  Path('holdout').mkdir(exist_ok=True)
  with ThreadPoolExecutor(4) as pool:list(pool.map(solve,pairs()))
 else:forecast()
