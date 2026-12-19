from pathlib import Path
s=Path('pencil.py').read_text().split("\nif __name__")[0]
s=s[:s.index(' intro=')]+'''
 intro=([(0,.39459),(0,.406)] if odd else [(1,.78765),(1,.78872),(2,.44869),(0,.39459),(2,.034)])
'''+s[s.index(' for mode,om in intro:'):]
s=s.replace('if mode==2 and not odd:','if mode==2 and not odd and om>.1:').replace('1j*om+(2.4e-5 if odd else 5e-6)','1j*om+1e-5')
s=s.replace('for e in [0,1e-7,1e-5]:','''for rng in [0,620,646,647,648,649]:
   e=1e-5 if rng else 0
   g=np.random.default_rng(rng).normal(size=(2,25,5))*np.array([1,.4])[:,None,None]
   seed=g[:,None]*np.exp(-r*r/288)[None,:,None,None]''')
s=s.replace("name=f'{label}", "name=f'blind_{label}")
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(0,.05,1,150,o) for o in [1,0]]))
