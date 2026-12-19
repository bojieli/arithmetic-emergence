from pathlib import Path
s=Path('band.py').read_text().replace('0,1,3,300','0,0,3,300').replace('range(-8,10)','range(-16,17)').replace('i*2.5e-5','i*1e-4').replace('(-.4 if sign==1 else 1.2)','(-.4 if sign==1 else .15)').replace('.00905+', '.00889+').replace('max_workers=3','max_workers=2')
exec(s)
