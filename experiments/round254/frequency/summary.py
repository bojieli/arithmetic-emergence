from pathlib import Path
import json
def load(path):return json.loads(Path(path+'.json').read_text())
strict=load('prediction')['r0-.1']['fields']
mod=load('forecast')
for index,row in enumerate([strict]+[q['fields'] for q in mod.values()]):
 print('continuum',index*.5,*[(round(v['base'][x]*1.e6,5),round(100*(v['base'][x]/v['ray'][x]-1),5)) for b,v in row.items() for x in ('theta' if b!='0' else 'delay',)])
for key in ('coarse','middle','fine'):
 if not Path(f'{key}-2.json').exists():continue
 orig=load(key+'-k0')
 items=['0/0','0/8','0/16','0/24']
 def read(v):return [v['primary'][tag]['delay' if tag=='0/0' else 'angle']*1.e6 for tag in items]
 print('original',key,read(orig))
 for i in (1,2):
  v=load(f'{key}-{i}');c=load(f'{key}-{i}-comparison')
  print(key,i,read(v))
  z=v['controls']
  print('phase/group/nominal',z['phase'],z['group'],z['nominal'])
  print('uniform',z['uniform']['delay']*1.e6,z['spec']['delay']*1.e6,z['nondispersive']*1.e6,z['relative'],'free',z['free'])
  if 'checks' in v:print('validation',v['checks'])
  print('pct',*(100*max(abs(v['observed']-v[k])/abs(v['observed']) for v in c.values()) for k in ('forecast','ray','narrow','long')))
  print('residual',min(f['residual'] for f in v['primary'].values()),max(f['residual'] for f in v['primary'].values()))
