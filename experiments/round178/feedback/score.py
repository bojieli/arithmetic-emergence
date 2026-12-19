import json,math,gzip
from read import read
from pathlib import Path
def measure(data):
 a,b,seed,m,g,start,branches=data
 assert len(start)==86 and len(branches)==3
 first=[read(start[34],0,c)[0]for c in range(2)]
 target=a*b%5 if m&3==3 and g else 5
 assert [x[0]for x in branches]==([(first[1]+j)%5 for j in range(2)]+[-1]if first[1]!=5 else [-1]*3)
 assert all(x[:1]+x[2:]==y[:1]+y[2:]for x,y in [(start[-1],branches[-1][1][0])])
 labels=[]
 for branch,(v,rows)in enumerate(branches):
  expected=(a*(target+branch))%5 if target!=5 and branch<2 else 5
  assert all(abs(y[0]-34.5-.1*j)<1e-9 for j,y in enumerate(rows))
  response=[[read(y,1,ch)for ch in (0,1)] for y in rows]
  labels.append(dict(v=v,want=expected,response=response,enclosed=[min(rows[j][5:7])for j in (39,48)]))
 return dict(a=a,b=b,first=first,want=target,branches=labels,minimum=min(min(start[i][5:7]) for i in (34,43)))
def report(out):
 print('first',*[sum(x['first'][ch]==x['want']for x in out)for ch in range(2)],'of',len(out),'enclosure',min(x['minimum']for x in out))
 allb=[r for x in out for r in x['branches']]
 print('late minimum',*[min(r['enclosed'][i]for r in allb)for i in (0,1)])
 for ch in (0,1):
  act=[x for x in allb if x['want']!=5];off=[x for x in allb if x['want']==5]
  stats=lambda j:[sum(x['response'][j][ch][0]==x['want'] for x in act),sum(x['response'][j][ch][0]==5 for x in act),sum(x['response'][j][ch][0]!=5 for x in off)]
  print('channel',ch,'active and invalid',len(act),len(off),'correct,blank,false',stats(39))
  print('minimum distance to rounding boundary',min(.5-abs(t-round(t))for t in [r['response'][39][ch][-1]for r in act]))
  print('at 38.4',[[v['response'][39][ch][0]for v in x['branches']]for x in out[:5]])
  print('all-pass times',[(345+j)/10 for j in range(56) if stats(j)==[len(act),0,0]])
if __name__=='__main__':
 out=[measure(json.loads(row))for row in gzip.open('data.gz')]
 assert len(out)==25
 report(out)
 Path('results.json').write_text(json.dumps(out))
