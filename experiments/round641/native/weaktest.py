from pathlib import Path
s=Path('pencil.py').read_text().split("\nif __name__")[0]
s=s[:s.index(' intro=')]+'''
 intro=([(0,.407),(0,.411),(0,.413)] if odd else [(0,.407),(0,.411),(2,.006),(2,.012),(1,.81374)])
'''+s[s.index(' for mode,om in intro:'):]
s=s.replace('if mode==2 and not odd:','if mode==2 and not odd and om>.1:').replace('1j*om+(2.4e-5 if odd else 5e-6)','1j*om+1e-7')
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(2,dt,1,360,o) for dt in [.05,.1] for o in [1,0]]))
