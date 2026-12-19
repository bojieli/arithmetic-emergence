import run as a
from run import *
def file(u,h,L,b):return path((u,'full',h,L,b))
if __name__=='__main__':
 a.profiles={};a.freqs={}
 for u in [.8,1,1.2]:
  sol=exact.equilibrium(scale=u)
  r=exact.r0
  f,g,v=exact.evaluate(sol,r)
  a.profiles[u]=(r,v,f,g);a.freqs[u]=exact.freq(sol)
 with ThreadPoolExecutor(4) as pool:list(pool.map(generate,[(u,'full',.25,4 if b else 0,b) for u in [.8,1,1.2] for b in [0,-1,1]]))
