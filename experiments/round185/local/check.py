from acquire import *
import cmath,math
pred=json.loads(Path('predictions.json').read_text())['full']
with tempfile.TemporaryDirectory()as d:
 exe=d+'/ref'
 src=Path('send.cpp').read_text().replace('"read.inc"','"reference.inc"')
 subprocess.run(['c++','-I.','-O3','-std=c++17','-x','c++','-','-o',exe],input=src,text=True,check=True)
 done=set()
 for j,args in enumerate(design()):
  category=args[15]==3 and args[6]>0
  if category in done:continue
  done.add(category)
  raw=subprocess.check_output([exe,*map(str,args)],text=True)
  r=list(map(float,raw.splitlines()[-1].split()))
  assert abs(r[0]-29.4)<1e-9
  V,A,B=[complex(*r[i:i+2])for i in [11,13,15]]
  out=pred[j]
  err=max(abs(x-out[k])for k,x in zip(['v','a0','b1'],map(abs,[V,A,B])))
  y=round(2*cmath.phase(V*A*B.conjugate())/(math.tau/5))*3%5 if min(abs(A),abs(B))>1e-6 and abs(V)>1e-12 else None
  print('R178 reference',j,category,'decision',y,'max abs difference',err)
  assert y==out['label'] and err<1e-14
  if len(done)==2:break
