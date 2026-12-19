from pathlib import Path
exec(Path('score.py').read_text().split('scores={}')[0])
from sensitive import jobs
def revision(r,reuse):
 v=pair(r,reuse,0)
 a,b=v['first'],v['second']
 return [a['label'],b['ungated']if b['ratio']*1.024e-9>1e-11 and b['ref'] and b['E']>1e-6 else 7]
for key,r in R.items():
 b,mask,reuse,g=J[key]
 u=revision(r,reuse)
 exp=[2*b%7 if mask&3==3 and g else 7,-2*b%7 if mask&12==12 and g else 7]
 if u!=exp:print('revised failure',key,exp,u)
for k,(b,mask,g)in jobs.items():
 p=Path(k+'.gz')
 if 'partial'in sys.argv and not p.exists():continue
 job,r=json.loads(gzip.decompress(p.read_bytes()))
 exp=[b%7 if mask&3==3 and g else 7,-b%7 if mask&12==12 and g else 7]
 print(k,'expected',exp,'revised',revision(r,0))
 for m,t,u in [(0,206,262),(1,217,277)]:
  a=pair(r,0,m,t,u)
  print('trial',k,m,a['first']['label'],a['second']['label'],'raw magnitudes',a['first']['ratio']*[1.024e-9,1e-8][m],a['second']['ratio']*[1.024e-9,1e-8][m])
