from pathlib import Path
s=Path('band.py').read_text().replace('0,1,3,300','0,1,4,300').replace('range(-8,10)','[-24,-18,-16,13,16,20,24]').replace('z0=.000075+1j*(.00905+(-.4 if sign==1 else .2)*delta)','z0=.000001+1j*(.00905+.15*delta+sign*.00005)').replace('(-.4 if sign==1 else 1.2)','(-.4 if sign==1 else .2)').replace('if z.real>2e-5','if False')
exec(s)
