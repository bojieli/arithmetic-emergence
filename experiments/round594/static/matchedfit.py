from pathlib import Path
src=Path('longfit.py').read_text()
exec(src.split('for mode,dt in')[0])
s=src.split(' step=',1)[1]
for f in ['a','b']:
 for mode in ['native','equil']:
  dt=.05
  exec("for _ in [0]:\n step="+s.replace("size_mixed_","size_"+f+"_").replace('print(mode,dt','print(f,mode,dt'))
