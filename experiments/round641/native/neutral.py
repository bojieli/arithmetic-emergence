from pathlib import Path
s=Path('pencil.py').read_text().split("\nif __name__")[0]
s=s[:s.index(' intro=')]+'''
 intro=[(0,x) for x in ([.39459,.406,.3934,.399,.402,.407] if family==0 else [.407,.411,.413])] + [(2,.034)]
'''+s[s.index(' for mode,om in intro:'):]
s=s.replace('if mode==2 and not odd:','if mode==2 and not odd and om>.1:').replace('1j*om+(2.4e-5 if odd else 5e-6)','1j*om+1e-5')
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(3) as pool:list(pool.map(solve_case,[(f,dt,1,150,o) for f,dt in [(0,.05),(0,.1)] for o in [1,0]]))
