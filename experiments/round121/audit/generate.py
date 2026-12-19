from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from tempfile import TemporaryDirectory
import math,json,subprocess
delta=math.tau/5
def group(d):
 rows=[]
 for a in range(-1,5):
  if d==128 and a not in (-1,2):continue
  for b in range(-1,5):
   for q,g,alpha,beta in [(1,.001,0,0),(-1,.001,0,0),(0,.001,0,0),(1,0,0,0)]+([(1,.001,.43,.43),(1,.001,.43,.43+delta),(1,.001,0,math.pi/7)] if d==8 else []):
    rows.append([a,b,q,d,g,alpha,beta])
 text=''.join(' '.join(map(str,v))+'\n'for v in rows)
 raw=subprocess.check_output([exe],text=True,input=text)
 lines=iter(raw.splitlines())
 def parse(row):
  z={}
  for t in sorted(set([1,2,d,4*d,8*d])):
   l=list(map(float,next(lines).split()));assert l[0]==t and l[1]<1
   z[t]=l[1:]
  return [row,z]
 data=[parse(row)for row in rows]
 assert next(lines,None)==None
 print(d,len(data),flush=True)
 return data
with TemporaryDirectory()as tmp:
 exe=tmp+'/verify'
 subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off','cover.cpp','-o',exe],check=True)
 with ThreadPoolExecutor(4)as pool:
  Path('cover.json').write_text(json.dumps(sum(pool.map(group,[1,8,32,128]),[]),allow_nan=False))
