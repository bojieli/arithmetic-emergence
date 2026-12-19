from pathlib import Path
import sys,numpy as np
old=Path('../../round1259/scale')
srcfile=(old/'run.py').read_text().split('if __name__')[0]
exec(srcfile)
def delays(lag):return [0,266,510,776] if lag==4 else [0,lag]
def delay(t,lag):return .02*np.mean([delta(t-i) for i in delays(lag)],axis=0)
def drive(t,lag):return .02*np.mean([step(t-112-i)-step(t-368-i) for i in delays(lag)],axis=0)
def locate(u,h,L,b):
 if u==1 and L in [0,360]:return Path('../../round1255/nativeecho/data')/f'{h}_{L}_{b}_{3072 if b else 3104}.npz'
 if u!=1 and (L in [0,360] or (u==.8 and L==510) or (u==1.2 and L==266)):
  return old/path((u,'full',h,float(L) if L in [266,510] else L,b))
 return path((u,'full',h,L,b))
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 subprocess.run(['clang++','-O3','-std=c++17','-ffast-math','-mcpu=native','-I',src,'../../round1244/cycle/shell.cpp','-o','full'],check=True)
 profiles={};freqs={};jobs=[]
 for scale in [.8,1,1.2]:
  sol=exact.equilibrium(scale=scale)
  r=exact.r0
  f,g,u=exact.evaluate(sol,r)
  profiles[scale]=(r,u,f,g);freqs[scale]=exact.freq(sol)
  for h in [1,.5]:
   for L in [4,266,510]:
    for s in [-1,1]:
     if locate(scale,h,L,s).parent==Path('data'):jobs.append((scale,'full',h,L,s))
 assert len(jobs)==28
 with ThreadPoolExecutor(5) as pool:list(pool.map(generate,jobs))
