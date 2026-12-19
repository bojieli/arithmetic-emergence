import gzip,json,math,sys
from pathlib import Path
def read(name):
 with gzip.open(name+'.raw.gz','rt')as f:return [list(map(float,row.split()))for row in f]
def score(name):
 rows=read(name)
 def stat(seq):
  x=list(seq)
  return [min(x),sum(x)/len(x),max(x)]
 def win(t0,t1):
  subset=[x for x in rows if t0<=x[0]<=t1]
  o={}
  for i,r in [(8,50),(12,100),(16,200)]:
   for tag,f in [('a',lambda x:x[i]),('b',lambda x:x[i+1]),('cross',lambda x:2*x[i+2]),('u',lambda x:x[i]+x[i+1]+2*x[i+2])]:
    o[tag+str(r)]=stat(f(x)for x in subset)
  return o
 out=dict(E0=rows[0][1],dE=max(abs(x[1]+x[2]-rows[0][1])for x in rows),dM=max(abs(x[t]-rows[0][t])for x in rows for t in [4,5]),overlap=max(math.hypot(x[6],x[7])for x in rows),edge=max(x[3]for x in rows),peak=max((x[9],x[0])for x in rows),early=win(2400,4000),late=win(20000,24000))
 if rows[-1][0]>24000:out['extra']=win(rows[-1][0]-4000,rows[-1][0])
 return out
if __name__=='__main__':
 d={}
 for path in sorted(Path('.').glob('*.raw.gz')):
  name=path.name[:-7];o=score(name);d[name]=o
  def fmt(x):return ' '.join('%.4f'%v for v in x)
  a=o['early'];l=o['late']
  print(name,'early a,b',fmt(a['a50']),fmt(a['b50']),'late a,b,u',fmt(l['a50']),fmt(l['b50']),fmt(l['u50']),'energy',format(o['dE'],'.2g'),'edge',format(o['edge'],'.2g'),'peak',o['peak'])
 for key,x in d.items():
  if key.startswith('in')or key.startswith('out'):
   a='ain'if key.startswith('in')else'aout'
   if a in d and 'b'in d:
    gain=x['late']['u50'][1]-d[a]['late']['u50'][1]-d['b']['late']['u50'][1]
    print(key,'gain',gain)
 Path('summary.json').write_text(json.dumps(d,indent=1))
