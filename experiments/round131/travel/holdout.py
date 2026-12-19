from pathlib import Path
s=Path('run.py').read_text().split('jobs=')[0]
exec(s)
src=Path('move.cpp').read_text()
changed=src.replace('sign*.6,G=sign?1.25:1','sign*.8,G=sign?5./3:1').replace('(sign?20:16)*d','(sign?80*d/3:16*d)')
jobs=[(12,1,a,b,1,1,.001) for a in range(-1,5)for b in range(-1,5)]+[(12,-1,3,b,1,1,.001)for b in range(5)]+[(12,1,2,b,1,1,0)for b in range(5)]+[(12,1,2,b,-1,1,.001)for b in (1,2)]
with tempfile.TemporaryDirectory()as t:
 exe=t+'/run'
 def build(code):sp.run(['c++','-std=c++17','-x','c++','-O3','-','-o',exe],input=code,text=True,check=True)
 build(changed)
 with ThreadPoolExecutor(5)as pool:out=list(pool.map(calc,jobs))
 for j,f in out:
  if min(j[2:4])<0:
   for k in f:k['target']=None
 build(src.replace('stride)/.006','stride)/.003').replace('j<8;j++','j<16;j++').replace('dt/(8*G)','dt/(16*G)'))
 out.append(calc((8,1,2,2,1,1,.001)))
Path('holdout.json').write_text(json.dumps(out))
