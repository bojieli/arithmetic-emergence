import json
from pathlib import Path
def read(x):return json.loads(Path(x+'.json').read_text())
D=read('sensor');A=read('audit');S=read('scramble')
print('carrier calibrated-outer magnitude-outer magnitude-four W=0,8 only magnitude-four sorted-inner unit varied misses')
for k,v in D.items():
 assert A[k]['err']<v['spatial']+1.e-11 and v['error']<1.e-11
 z=[v[m]['all'][sites]['peak'] for m,sites in [('0','16 11'),('1','16 11'),('1','16 21 6 11')]]
 a,b=S[k]['unit/inner'],S[k]['drift/inner']
 print(k,*z,v['1']['both']['16 21 6 11']['peak'],a['minimum'],b['minimum'],a['miss'],b['miss'])
