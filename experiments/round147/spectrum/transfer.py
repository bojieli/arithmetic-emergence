from pathlib import Path
import json,tempfile,subprocess as sp
data=json.loads(Path('waves.json').read_text())
with tempfile.TemporaryDirectory()as tmp:
 exe=tmp+'/run';sp.run(['c++','-O3','-std=c++17','transfer.cpp','-o',exe],check=True)
 for j,r in data:
  if j[6] or j[-2]<3:continue
  loc='\n'.join(str(round(x[10]*40))for x in r)
  out=sp.check_output([exe],input=loc,text=True).splitlines()
  assert len(out)==len(r)==401
  i=(j[-2]-3)*6+int(bool(j[-1]))*3
  err=[max(abs(float(a)-b)for a,b in zip(y.split()[i:i+3],x[11:26:5],strict=True))for x,y in zip(r,out)]
  print(j[-2:],max(err[260:311]),max(err))
  assert max(err[260:311])<1e-14
