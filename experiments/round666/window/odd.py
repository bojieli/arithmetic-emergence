from pathlib import Path
exec(Path('poles.py').read_text().split('\nexec(s)')[0])
s=s.replace('odd=0;family=2','odd=1;family=2').replace("f'pole_","f'odd_")
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 jobs=[(i/1000,1,500,4,r) for i,r in zip(range(407,415),[2.957,2.94,2.925,2.91,2.889,2.865,2.836,2.8023])]
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,jobs))
