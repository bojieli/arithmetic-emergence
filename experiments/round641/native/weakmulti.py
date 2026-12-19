from pathlib import Path
s=Path('weaktest.py').read_text().split('\nexec(s)')[0]
exec(s)
s=s[:s.index(' intro=')]+'''
 intro=[(2,o) for o in [.01187,.01193,.01198,.012045,.012105,.01215]]
'''+s[s.index(' for mode,om in intro:'):]
s=s.replace('1j*om+1e-7','1j*om+1e-7').replace("name=f'{label}","name=f'multi{R}_{label}")
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(2,dt,1,360,0) for dt in [.05,.025,.1,.001]]))
