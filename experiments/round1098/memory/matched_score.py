from pathlib import Path
import csv
for seed in ('10981','10982'):
 Path(seed+'.combined').write_text(''.join(Path(seed+'.'+bit+'.result').read_text() for bit in ['1','-1']))
Path('native.combined').write_text(''.join(r+'\n' for r in Path('native.txt').read_text().splitlines() if tuple(r.split()[:2]) in [('peak','3'),('rms','4'),('fine','3'),('rmsfine','4')]))
s=Path('score.py').read_text().replace("name+'.txt'","name+'.combined'").replace('==18','==8').replace('scores.csv','matched.csv').replace("'dilation','abelian','generic'","'10981','10982'")
exec(s)
