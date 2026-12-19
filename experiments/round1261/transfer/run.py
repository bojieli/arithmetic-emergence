from pathlib import Path
hist=Path('../../round1260/shared')
comp=Path('../../round1256/composition')
exec((hist/'run.py').read_text().split("if __name__=='__main__':")[0].replace("exec(srcfile)","exec(srcfile.replace(\"'./full'\",\"exe\"))"))
def get(u,h,b):
 if u in ('21','12'):
    return path((u,'full',h,4,b)) if b else comp/u/'data'/f'{h}_0_0_3104.npz'
 dest=locate(u,h,4 if b else 0,b)
 return hist/dest if dest.parent==Path('data') else dest
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 profiles={};freqs={}
 for k in ['21','12']:
    profiles[k]=np.loadtxt(comp/k/'profile.txt').T
    freqs[k]=np.loadtxt(comp/k/'params.txt')[:2]
 jobs=[(k,'full',h,4,b) for h in [1,.5] for k in ('21','12') for b in (1,-1)]
 with tempfile.TemporaryDirectory(dir='.') as tmp:
    exe=Path(tmp)/'full'
    subprocess.run(['clang++','-O3','-std=c++17','-ffast-math','-mcpu=native','-I',src,'../../round1244/cycle/shell.cpp','-o',exe],check=True)
    with ThreadPoolExecutor(4) as pool:list(pool.map(generate,jobs))
