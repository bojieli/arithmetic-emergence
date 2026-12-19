from run import *
from pathlib import Path
base=Path('../../round1240/ground')
r,U,F,G=np.loadtxt(base/'profile.txt').T
w,v,C,*_=np.loadtxt(base/'params.txt')
def execute(case):
 h,d,T,kind=case
 dest=f'{kind}_{h}_{d}_{T}'
 args=[h,d,T,16,.08,1,int(kind not in ('linear','freegauss'))]
 if kind not in ('gauss','freegauss'):
  x=h*np.arange(1,int(np.ceil((np.sqrt(.95)*T+86)/h))+1)
  f,g,m=[np.interp(x,r,y,right=0) for y in [F,G,U]]
  m[x>r[-1]]=C/x[x>r[-1]]
  path=Path(dest+'.txt')
  np.savetxt(path,np.c_[f,g,-m,w*x/x,v*x/x])
  args.append(str(path))
 raw=subprocess.check_output(['./radial',*map(str,args)])
 if kind not in ('gauss','freegauss'):path.unlink()
 Path(dest+'.csv').write_bytes(raw)
 return dest
if __name__=='__main__':
 cases=[(h,d,768,kind) for h,d in [(1,4),(.5,4),(1,8)] for kind in ['ground','gauss','linear','freegauss']]
 with ThreadPoolExecutor(5) as pool:
  for name in pool.map(execute,cases):print(name,flush=True)
