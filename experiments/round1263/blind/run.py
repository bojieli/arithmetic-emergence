from pathlib import Path
exec(Path('../../round1259/scale/run.py').read_text().split("if __name__")[0])
from wave import field,cases
def delay(t,k):return .02*field(t,k,True) if k else t*0.
def drive(t,k):return .02*field(t,k) if k else t*0.
if __name__=='__main__':
 subprocess.run(['shasum','-a','256','-c','forecast.sha256'],cwd='../tangent',check=True)
 subprocess.run(['shasum','-a','256','-c','freeze.sha256'],check=True)
 Path('data').mkdir(exist_ok=True)
 sol=exact.equilibrium(scale=1)
 r=exact.r0
 f,g,u=exact.evaluate(sol,r)
 profiles={1:(r,u,f,g)};freqs={1:exact.freq(sol)}
 for mode,file in [('full','../../round1244/cycle/shell.cpp'),('five','../../round1251/stationary/five.cpp')]:
  subprocess.run(['clang++','-std=c++17','-O3','-ffast-math','-mcpu=native','-I',src,file,'-o',mode],check=True)
 jobs=[(1,m,h,k,b) for h in [.5,1] for m in ['five','full'] for k in [0,*cases] for b in ([-1,1] if k else [0])]
 with ThreadPoolExecutor(5) as pool:list(pool.map(generate,jobs))
