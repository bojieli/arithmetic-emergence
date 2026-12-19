from pathlib import Path
s=Path('weaktest.py').read_text().split('\nexec(s)')[0]
exec(s)
s=s[:s.index(' intro=')]+'''
 intro=[(0,.407),(2,.012),(1,.81374)] if not odd else [(0,.407)]
'''+s[s.index(' for mode,om in intro:'):]
s=s.replace('name=f\'{label}',"name=f'fine{R}_{label}")
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(2,dt,1,395,o) for dt in [.025,.05,.1,.001] for o in [1,0]]+[(2,.05,.5,350,o) for o in [0,1]]))
