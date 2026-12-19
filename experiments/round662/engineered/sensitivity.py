from pathlib import Path
exec(Path(__file__).with_name('solve.py').read_text().split('\nexec(s)')[0])
s=s[:s.index(' intro=')]+'''
 intro=[(2,.02131)]
'''+s[s.index(' for mode,om in intro:'):]
s=s.replace('engineered/basis_','engineered/sens{R}_')
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(2,.05,.5,350,0),(2,.05,1,395,0),(2,.025,1,395,0),(2,.001,1,395,0)]))
