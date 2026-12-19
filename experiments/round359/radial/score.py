from pathlib import Path
import gzip,json,math
def load(key):
 lines=gzip.decompress(Path(key+'.gz').read_bytes()).decode().splitlines()
 args=json.loads(lines[0])
 data=[list(map(float,x.split()))for x in lines[1:]]
 return args,data
def score(key):
 args,x=load(key)
 bad=next((int(t[0])for t in x if not all(math.isfinite(y)for y in t)),None)
 good=x if bad==None else x[:bad//8]
 z=dict(args=args,last=good[-1][0],failure=bad,action=max(abs(t[1]-1)for t in good),energy=good[0][7],drift=max(abs(t[7]+t[8]-good[0][7])for t in good),peak2h=max(t[5]for t in good),peak25=max(t[2]for t in good),peak50=max(t[3]for t in good),peakK=max(t[9]for t in good),stiff=max(t[16]for t in good))
 for end in (6400,12800):
  if z['last']>=end:
   late=good[(end-1600)//8:end//8+1]
   z[str(end)]=[[min(t[i]for t in late),max(t[i]for t in late),sum(t[i]for t in late)/len(late)]for i in [2,3,4]]
 return z
def diff(a,b):
 _,x=load(a);_,y=load(b)
 return [max(abs(t[i]-u[i])for t,u in zip(x,y))for i in [2,3,4]]
if __name__=='__main__':
 o={p.stem:score(p.stem)for p in sorted(Path('.').glob('*.gz'))}
 for k,y in o.items():
  late=y.get('12800',y.get('6400',[[0]*3]*3))
  print(k,y['last'],*[f'{v:.6g}'for v in (y['action'],y['drift'],y['peak2h'],y['peak25'],*late[0],*late[1])])
 for d,l in [(2,1),(2,78),(3,1),(4,1),(4,78),(5,1)]:
  for s in ['fine','box','wall']:
   k=f'{d}_{l}'
   if s+k in o:print('diff',s+k,*diff('sync'+k,s+k))
 for s in ['step5','fine5','wide5','long5']:
  if s in o:print('diff',s,*diff('stable5',s))
 Path('results.json').write_text(json.dumps(o,indent=2,allow_nan=False))
