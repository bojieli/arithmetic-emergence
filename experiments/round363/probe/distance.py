from symmetric import *
s=Path('grid.cpp').read_text().replace('lround(49/h)','lround(65/h)')
Path('far.cpp').write_text(s)
sp.run(['g++','-std=c++17','-O3','-march=native','-ffast-math','-fopenmp-simd','far.cpp','-o','far'],check=True)
src=Path('symmetric.py').read_text().split('cases=dict(')[0].replace("('./triple' if key.startswith('ZT')else './grid')","'./far'")
exec(src)
todo=[(f'D{d}_{i}',dict(d=d,X=100,W=144,A=.01*i))for d in [24,32,40]for i in [0,1]]
with cf.ThreadPoolExecutor(max_workers=6)as pool:list(pool.map(runOdd,todo))
