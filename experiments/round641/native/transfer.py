from pathlib import Path
exec(Path('basis.py').read_text().split('\nexec(s)')[0])
s=s.replace("name=f'basis_","name=f'transfer_")
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(0,dt,h,150,o) for dt,h in [(.025,1),(.05,.5)] for o in [0,1]]))
