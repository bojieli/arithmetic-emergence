from solve import *
a,b=[json.loads(Path(x+'.json').read_text())for x in ['results','bounds']]
assert len(a)==len(b)==72
assert all(x['minH']>0 and x['check']<1e-7 and x['tensor']['field_error']<1e-6 for x in a)
assert all(x['kernel_error']<1e-6 for x in b)
for x in a:
 for k in ['energy','instant','tensor']:
  assert x[k]['grad']<1e-10 and x[k]['mincurv']>0
 if x['n']==512:
  for k in ['binding','width_ratio']:assert abs(x['tensor'][k]-1)<.01
  if x['v0']==.9:
   assert x['instant']['binding']<.4 and x['energy']['binding']>700
for x in b:
 if x['n']==512:assert max(abs(y-1)for y in x['tensor'])<.001
for x in a:
 if x['n']==512 and x['r']==1 and x['axis']==[0,0,1]:
  print(x['v0'],x['tensor']['momentum'],x['tensor']['binding'],x['instant']['binding'])
