from pathlib import Path
import stationary as S
src=Path('../../round571/sensitivity/finite.py').read_text().split('def solve(X')[1].split('def solve_case')[0]
exec('def solve(X'+src.replace('1e-9','1e-12').replace('1e-7','1e-10'),S.__dict__)
exec(Path('scaling.py').read_text().split('if __name__')[0].replace('  pred=0','  X,w,it=solve(X,r,w,1,Q)\n  pred=0'))
if __name__=='__main__':
 with ProcessPoolExecutor(2) as pool:list(pool.map(run,[0,1]))
