from pathlib import Path
exec(Path('../../round1259/scale/run.py').read_text().split("if __name__")[0])
from wave import field,cases
def delay(t,k):return .02*field(t,k,True) if k else t*0.
def drive(t,k):return .02*field(t,k) if k else t*0.
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 sol=exact.equilibrium(scale=1)
 r=exact.r0
 f,g,u=exact.evaluate(sol,r)
 profiles={1:(r,u,f,g)};freqs={1:exact.freq(sol)}
 subprocess.run(['clang++','-std=c++17','-O3','-ffast-math','-mcpu=native','-I',src,'../../round1244/cycle/shell.cpp','-o','full'],check=True)
 jobs=[(1,'full',h,k,b) for h in [.5,1] for k in cases for b in ([1,-1] if len(sys.argv)>1 else [.05,-.05])]
 with ThreadPoolExecutor(5) as pool:list(pool.map(generate,jobs))
