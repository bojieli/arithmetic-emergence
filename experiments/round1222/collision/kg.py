from pathlib import Path
import numpy as np,tempfile,subprocess,concurrent.futures
def lin():
 for h in (.25,.125,.0625):
    yield h,0,0
    for delta in ((.2,-.2) if h==.0625 else (.2,-.2,.1,-.1,.05,-.05)):
        for form in (0,1,2):yield h,delta,form
if __name__=='__main__':
 with tempfile.TemporaryDirectory(dir='.') as tmp:
    exe=Path(tmp)/'kg'
    subprocess.run(['c++','-std=c++17','-O3','-march=native','kg.cpp','-o',exe],check=True)
    def run(q):
        z=np.loadtxt(subprocess.check_output([exe,*map(str,q)]).splitlines())
        np.savez_compressed('linear/%s_%s_%s.npz'%q,z=z)
        print(*q,flush=True)
    Path('linear').mkdir(exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(3) as pool:list(pool.map(run,lin()))
