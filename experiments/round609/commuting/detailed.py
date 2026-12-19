from pathlib import Path
s=Path('more.py').read_text().split("if __name__")[0]
exec(s.replace("name=f'extra","name=f'check").replace("'./extra'","'./verify' if m=='solo' else './extra'"))
jobs=[(f,'solo',0,1,h,dt,1500,0) for f in ['mixed','pure'] for h,dt in [(1,.05),(.5,.05),(1,.025)]]
jobs+=[('mixed','uniform',0,0,1,.1,150000,e) for e in [0,.01,-.01]]
jobs+=[('weak','uniform',0,0,1,.1,150000,e) for e in [0,.01,-.01]]
with ThreadPoolExecutor(6) as pool:list(pool.map(work,jobs))
