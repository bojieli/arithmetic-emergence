from pathlib import Path
s=Path('discrete.py').read_text().split('\nif __name__')[0]
s=s.replace('round677/crossover/core_','round666/window/core_')
exec(s)
targets={'lo':[.412,.016597099,.016322841],'hi':[.414,.014872989,.014807314]}
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(tag,dt,1,500,0) for tag in targets for dt in [.025,.05]]))
