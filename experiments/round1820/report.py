from pathlib import Path
import subprocess,sys
rows=subprocess.check_output([sys.executable,'memory.py'],text=True)
Path('memory.txt').write_text(rows)
for tag in ('one','zero'):
 for h in ('.125','.0625'):
  name=tag+h
  r=[x.split() for x in rows.splitlines() if x.split()[0]==name]
  if not r:continue
  assert len(r)==6
  a=[x.split() for x in Path(name+'/summary.txt').read_text().splitlines()]
  print(name,'passed',sum(x[5]=='True' for x in a),'peak pair',max(float(x[9]) for x in a),'late by site',*[max(float(x[3]) for x in r if int(x[1])==i) for i in range(3)])
