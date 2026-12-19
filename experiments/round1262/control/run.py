from pathlib import Path
source=Path('../../round1260/shared')
exec((source/'run.py').read_text().split("if __name__=='__main__'")[0])
def delays(lag):
 return {100:[0,100,676,776],259:[0,259,517,776],4:[0,266,510,776]}[lag]
def locate(u,h,L,b):
 if not b:
  if u==1:return Path('../../round1255/nativeecho/data')/f'{h}_0_0_3104.npz'
  return old/path((u,'full',h,0,0))
 return (source if L==4 else Path('.'))/path((u,'full',h,L,b))
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 subprocess.run(['clang++','-O3','-std=c++17','-ffast-math','-mcpu=native','-I',src,'../../round1244/cycle/shell.cpp','-o','full'],check=True)
 profiles={};freqs={}
 for scale in [.8,1,1.2]:
  sol=exact.equilibrium(scale=scale)
  r=exact.r0
  f,g,u=exact.evaluate(sol,r)
  profiles[scale]=(r,u,f,g);freqs[scale]=exact.freq(sol)
 jobs=[(u,'full',h,L,b) for L in [100,259] for h in [1,.5] for u in [.8,1,1.2] for b in [1,-1] if not locate(u,h,L,b).exists()]
 with ThreadPoolExecutor(5) as pool:list(pool.map(generate,jobs))
