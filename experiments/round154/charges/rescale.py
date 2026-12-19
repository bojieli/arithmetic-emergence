from pathlib import Path
import json,math
v=json.loads(Path('initial.json').read_text());u=json.loads(Path('spectrum.json').read_text())
for x,y in zip(v,u):
 w=v[0]['J']/x['J']
 x['amp']*=math.sqrt(w)
 x['Efree']=w*y['E']
 for k in ('energy','square','bare','bond','action','J'):x[k]*=w
 for d,c in x['calculations'].items():
  c['source']*=w
  c['energy']*=x['Efree']/u[0]['E']
  for k in c['forecasts']['source']:
   c['forecasts']['source'][k]*=w
   c['forecasts']['energy'][k]*=x['Efree']/u[0]['E']
Path('predictions.json').write_text(json.dumps(v,indent=2)+'\n')
for x in v:print(x['high'],x['width'],x['amp'],x['J'],x['calculations']['30']['source'])
