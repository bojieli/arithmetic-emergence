from run import *
src=Path('one.py').read_text().split('with tempfile.TemporaryDirectory()')[0]
exec(src)
with tempfile.TemporaryDirectory()as t,open('polarity.jsonl','w')as f:
 exe=t+'/one'
 subprocess.run(['c++','-O3','-I.','-std=c++17','-x','c++','-','-o',exe],input=generate(),text=True,check=True)
 rows=[(tag,w,g,h,off,pair)for tag,w,g,old,off,pair in jobs2()if tag=='main'for h in (-.47,.01)]
 args=''.join(' '.join(map(str,j[1:]))+'\n'for j in rows)
 results=subprocess.check_output([exe],input=args,text=True).splitlines()
 for j,r in zip(rows,results,strict=True):
  v=list(map(float,r.split()));assert len(v)==283
  f.write(json.dumps([j,v[:-1:2],v[1::2],v[-1]])+'\n')
