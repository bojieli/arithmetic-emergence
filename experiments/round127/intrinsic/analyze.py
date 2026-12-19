import math,json
from pathlib import Path
rows=json.loads(Path('results.json').read_text())
main={(r['source'],r['d'],r['N0'],r['law']):r for r in rows if r['mesh']==.005}
ref=json.loads(Path('../../round126/scale/results.json').read_text())['runs']
err=max(abs(main[t['m'],int(1/t['eps']),t['N'],'fixed_N'][x]/t[y]-1)for t in ref for x,y in [('action','action'),('peak_physical','neutral'),('rms','rms'),('detuning','frequency_deficit')])
coarse=[r for r in rows if r['mesh']!=.005]
mesh={}
for field in ['m','lag','sextic','filter','total','linear']:
 mesh[field]=max(abs(x[field]/y[field]-1)for t in coarse for x,y in zip(t['obs'],main[t['source'],t['d'],t['N0'],t['law']]['obs']))
print('archive',err,'mesh',mesh,'averages',max(t['interpolation_test']for t in rows),max(t['interpolation_test']for t in rows if t['weak']))
for r in (1,2):
 for law in ('fixed_N','fixed_action'):
  for d in (1,2,4,8,16,32,128,256):
   t=main[r,d,1,law];core=t['obs'][0];av=t['obs'][-1]
   print(r,law,d,*['%.6g'%x for x in [t['N'],t['action'],t['peak_physical'],t['peak_normalized'],t['detuning'],core['lag'],core['sextic'],core['filter'],core['total'],av['lag'],av['total']]])
print('profiles')
for r,d,n,law in [(1,1,1,'fixed_N'),(2,1,1,'fixed_N'),(1,8,1,'fixed_N'),(1,8,1,'fixed_action'),(1,32,1,'fixed_action'),(1,1,.25,'fixed_N')]:
 print(r,d,n,law)
 for x in main[r,d,n,law]['obs']:print(x['radius'],*['%.6g'%x[k]for k in ['m','lag','linear','sextic','filter','total']])
def ratio(a,b):return math.log(a/b,2)
slopes=[]
for r in [1,2]:
 for law in ['fixed_action','fixed_N']:
  for N in (1,.25):
   for d in [4,8,16,32,64,128]:
    a,b=(main[r,j,N,law]for j in (d,2*d))
    slopes.append(dict(r=r,law=law,N=N,d=d,weak=a['weak']and b['weak'],**{k:ratio(a[k],b[k])for k in ['detuning','peak_physical','peak_normalized','rms','N']if k!='N'},**{k:ratio(a['obs'][0][k],b['obs'][0][k])for k in ['lag','sextic','filter','total']}))
Path('checks.json').write_text(json.dumps(dict(archive=err,mesh=mesh,slopes=slopes),indent=1))
