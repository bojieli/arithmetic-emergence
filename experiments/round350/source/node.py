from pathlib import Path
s=Path('extend.py').read_text().split('  for h in (')[0].replace('1.075,1.125,1.25,1.5','1.084,1,1.125').replace('Path(\'solver.cpp\').read_text()', '''Path('solver.cpp').read_text().replace('?1.:1.1','?1.:1.+delta')''')
exec(s+"""
  for h,D in ([(.25,600),(.25,300),(.125,600)] if N==1.084 else [(.25,600)]):
   for sign in (-1,1):
    run(f'm{N}_{h}_{D}_{sign}',['breathe',N,1800,h,900+D,.5,0,.03*sign,D,100,900])
""")
