from pathlib import Path
s=Path('band.py').read_text().replace('0,1,3,300','0,1,4,300').replace('range(-8,10)','[-20,-18,-17,-16,-15,-14,-13,-12,8,9,10,11,12,13,14,16,20]').replace('(-.4 if sign==1 else 1.2)','(-.4 if sign==1 else .2)').replace('if z.real>2e-5','if z.real>2e-5')
exec(s)
