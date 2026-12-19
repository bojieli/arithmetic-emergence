from pathlib import Path
s=Path('weaktest.py').read_text().split('\nexec(s)')[0]
exec(s)
s=s[:s.index(' intro=')]+'''
 intro=[(2,.00006),(2,.00009),(2,.00012),(2,.00004)]
'''+s[s.index(' for mode,om in intro:'):]
s=s.replace("name=f'{label}","name=f'soft{R}_{label}")
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(2,dt,1,380,0) for dt in [.025,.05,.1,.001]]))
