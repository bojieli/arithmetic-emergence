from score import *
from held import J
names=[u[0]for u in J]
samples=[294,303,374,384,385,386,393,395,400]
out={}
for p in sorted(Path('.').glob('*.gz')):
 name=p.stem
 j,s,r=data(name)
 w=expected(j)
 sel={t:[read(r[t],int(t>300),c)for c in (0,1)] for t in (294,374,384,385,386)}
 def test(c,t):return sel[t][c][0]==w[int(t>300)]
 ok=all(test(c,t)for c in [0,1]for t in (294,384))
 sep=all(test(0,t)for t in (294,384,385,386)) and all(test(1,t)for t in (294,374))
 v=dict(job=j,conf=s,label=w,readings=sel,joint=ok,separate=sep,Q=r[260][2],Qrelative=max(abs(y[2]/r[260][2]-1)for y in r.values()),shares={t:r[t][5:7]for t in samples},window=min(min(r[t][5:7])for t in range(294,396)),firstloss=next((t/10 for t in range(386,401)if min(r[t][5:7])<.5),None))
 out[name]=v
 print(name,w,'joint',ok,'separate',sep,'Q',round(v['Q'],7),'worst',round(v['window'],6),'loss',v['firstloss'])
assert len(out)==26
for name,s,j,t in J:assert list(s)==out[name]['conf']and j==out[name]['job']
for group in [names[:10],names[10:]]:
 print('group',group[0],len(group))
 for key in ('joint','separate'):print(key,sum(out[n][key]for n in group))
 for t in samples:
  print(t/10,*[min(out[n]['shares'][t][i]for n in group)for i in [0,1]])
 for c in (0,1):
  active=[out[n]['readings'][t][c]for n in group for t in (294,384)if out[n]['label'][int(t>300)]<5]
  print(c,len(active),'angular margin (bins)',min(.5-abs(y[4]-round(y[4]))for y in active),'amplitude/gate',min(y[1]for y in active)/(1e-12 if c else 1.024e-9),'ref/gate',min(min(y[2:4])for y in active)*1e6)
  for t in [374,385]:
   print('misses',t,c,[(n,out[n]['readings'][t][c][0])for n in group if out[n]['readings'][t][c][0]!=out[n]['label'][1]])
print('max drift from 26',max(out[n]['Qrelative']for n in names))
for i in ('0','1'):
 print('matched difference',max(abs(out['train'+i+'0']['shares'][t][z]-out['equal'+i]['shares'][t][z])for t in samples for z in [0,1]))
 for key in ['original'+i,'equal'+i,'train'+i+'0']:
  print(key,[round(min(out[key]['shares'][t]),6)for t in samples])
r=data('full2')[2]
for t in (260,*samples,450,500,550,600):print('tail',t/10,*r[t][5:7])
Path('results.json').write_text(json.dumps(out,indent=1)+'\n')
