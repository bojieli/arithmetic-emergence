from pathlib import Path
s=Path('weaktest.py').read_text().split('\nexec(s)')[0]
exec(s)
s=s[:s.index(' intro=')]+'''
 intro=[(2,.02131),(2,.15994),(2,.47410)] if h==1 else [(2,.02131)]
'''+s[s.index(' for mode,om in intro:'):]
s=s.replace("name=f'{label}","name=f'test{R}_{label}").replace('om>.1','om>.3')
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(2,dt,1,395,0) for dt in [.05,.025,.001,.1]]+[(2,dt,.5,350,0) for dt in [.05,.025]]))
