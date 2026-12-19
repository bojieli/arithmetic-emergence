from pathlib import Path
s=Path('weaktest.py').read_text().split('\nexec(s)')[0]
exec(s)
s=s[:s.index(' intro=')]+'''
 intro=[(2,.02182)] if odd else [(2,.02131),(2,.02182),(2,.15422),(2,.46838)]
'''+s[s.index(' for mode,om in intro:'):]
s=s.replace("name=f'{label}","name=f'fast{R}_{label}").replace('om>.1','om>.3')
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(2,dt,1,360,o) for o in [0,1] for dt in [.05,.025]]))
