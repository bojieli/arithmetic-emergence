from pathlib import Path
import inspect
s=Path('../../round677/crossover/wave.py').read_text().split('if __name__')[0]
def get(extra):
 ss=s.replace('  X[j]=solve(j,j*w-om,src)','  X[j]=solve(j,j*w-om,src)\n  if j==0:X[j]='+extra)
 env={}
 exec(ss,env)
 return env['rates']
orig=get('X[j]')
restricted=get('X[j]-X[j].mean(axis=1,keepdims=True)')
s=s.replace('  X[j]=solve(j,j*w-om,src)','  X[j]=solve(j,j*w-om,src)\n  if j==0:X={0:np.broadcast_to(X[j].mean(axis=1,keepdims=True),X[j].shape)}').replace('norm=2*b*np.sum(abs(X[2]*r[:,None])**2)*h','norm=2*b*np.sum(abs(qsp(np.minimum(s,39.99))[:,None]*U[:,branch])**2)*h')
env={};exec(s,env)
only=env['rates']
for w in [.41335446,.41350446]:
 for i in [1,2]:
  a,c,d=[f(w,branch=i)[1]*1e12 for f in (orig,restricted,only)]
  print(w,i,'all, restricted, via uniform, interference, retained',a,c,d,a-c-d,c/a)
