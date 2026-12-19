from run import *
import subprocess,sys,time
from launch import remote
def acquire(r):
 i=r['id']
 p=Path(f'recovered{i}.txt')
 if p.exists():return
 width,amp,v=r['parameters']
 tmp=p.with_suffix('.tmp')
 start=time.monotonic()
 with tmp.open('wb') as f:
  subprocess.run(['ssh','-T','-o','BatchMode=yes','cloudml',remote+f'0 {v} 230 0 {amp} {width}'],input=Path('spatial.cu').read_bytes(),stdout=f,check=True)
 with open('recovered.log','a') as f:print(i,time.monotonic()-start,file=f)
 tmp.rename(p);print(p,flush=True)
def main():
 for h in ['protocol','analysis','freeze','inverse']:verify(h)
 a=json.loads(Path('inverse.json').read_text())
 assert len(a)==10
 out=[]
 for q in a:
  i=q['id']
  if '--generate' in sys.argv:acquire(q)
  p=Path(f'recovered{i}.txt')
  if not p.exists():continue
  forecast=rows(p)[-601:]
  y=[signal(forecast,j) for j in (3,5)]
  obs,stats=raw(rows(Path('cases.txt'))[i])
  assert stats['rounded']==q['measurements'][:2]
  assert float('%.8g'%obs[-1][0][4])==q['measurements'][2]
  rec=[]
  for k in [1,2,5,6]:
   x=[signal(obs[k],j) for j in (4,6)]
   r=assess(x,y,k,.0002)
   r['k']=k;rec.append(r)
  out.append(dict(i=i,center=max(abs(math.remainder(v[2]-t[1],100)) for v,t in zip(forecast,obs[-1][-601:])),records=rec))
 if not out:return
 name='recovered.json' if len(out)==10 else 'partial_recovery.json'
 Path(name).write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
 print('cases',len(out),'fine',sum(all(r['full']['fine'] for r in t['records']) for t in out))
 for l in ['mean','clock','local']:
  print(l,sum(all(r[l] for r in t['records']) for t in out))
 print('max center, peak, local tag',max(t['center'] for t in out),max(r['full']['peak'] for t in out for r in t['records']),max(r['tag']['local'] for t in out for r in t['records']))
if __name__=='__main__':main()
