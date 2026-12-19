from pathlib import Path
s=Path('weaktest.py').read_text().split('\nexec(s)')[0]
exec(s)
s=s[:s.index(' intro=')]+'''
 intro=[(2,o) for o in [.01160,.01172,.01184,.01196,.01208,.01220,.01232,.01244]]
'''+s[s.index(' for mode,om in intro:'):]
s=s.replace("name=f'{label}","name=f'odd{R}_{label}")
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(2,dt,1,360,1) for dt in [.05,.025]]))
