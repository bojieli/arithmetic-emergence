from pathlib import Path
s=Path('launch4.py').read_text()
s=s.replace("exec(compile(Path('polelaunch.py').read_text()[pos:],'launch4','exec'))","""exec(compile(Path('polelaunch.py').read_text()[pos:].split("for label in")[0],'launch4','exec'))""")
exec(s)
label='mixed'
for L in [250,360]:
 for h in [1.,.5]:
  for dt in [.001,.025,.05,.075,.1,.125,.15]:
   print('grid',L,h,dt)
   predict(1,-2,-.45377,dt,h,round(L/h))
