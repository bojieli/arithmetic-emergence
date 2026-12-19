from run import *
from reach import reach
def generate():
 s=source().replace('for(int z=0;z<5;z++)','for(int z=0;z<1;z++)').replace('n<=70','n<=140').replace('n==70','n==140')
 assert 'z<1;z++' in s
 return s
def jobs2():
 for w in range(10,71,2):
  yield ('main',w,.032,.47,0,0)
  if w in (14,28,42,60,70):
   yield ('translate',w,.032,.47,3,0)
   yield ('pair',w,.032,.47,0,1)
with tempfile.TemporaryDirectory()as t,open('one.jsonl','w')as f:
 exe=t+'/one'
 subprocess.run(['c++','-O3','-I.','-std=c++17','-x','c++','-','-o',exe],input=generate(),text=True,check=True)
 rows=list(jobs2())
 args=''.join(' '.join(map(str,j[1:]))+'\n'for j in rows)
 results=subprocess.check_output([exe],input=args,text=True).splitlines()
 for j,r in zip(rows,results,strict=True):
  v=list(map(float,r.split()));assert len(v)==283
  f.write(json.dumps([j,v[:-1:2],v[1::2],v[-1]])+'\n')
