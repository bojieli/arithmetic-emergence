from pathlib import Path
import subprocess as sp,tempfile
rows=[(.1,19.5,30/1.0995090485081085,99)]
for k,r in [(.1,20.2),(.075,21.7),(.05,23.2),(.025,24.7),(0,26.2)]:
 for F in [26,30,32,34,36,38,40,44]:
  rows.append((k,r,F,99))
for k,r in [(.1,16),(.1,18),(0,19.5),(0,23)]:
 for F in [28,32,36,40]:
  rows.append((k,r,F,99))
with tempfile.TemporaryDirectory()as tmp:
 exe=tmp+'/screen'
 sp.run(['c++','-O3','-ffp-contract=off','-std=c++17','screen.cpp','-o',exe],check=True)
 t=sp.check_output([exe],input=''.join(' '.join(map(str,row))+'\n'for row in rows),text=True)
 Path('free.txt').write_text(t)
 rows=[list(map(float,line.split()))for line in t.splitlines()]
 for k in [.1,.075,.05,.025,0]:
  print(k,max((min(z[4:]),z)for z in rows if z[0]==k))
