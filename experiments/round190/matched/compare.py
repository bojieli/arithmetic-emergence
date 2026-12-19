from evaluate import *
raw=json.loads(Path('matched-raw.json').read_text())
log=[list(map(float,k.split()[1:])) for k in Path('matched.log').read_text().splitlines() if k.startswith('prepV ')]
meta={}
assert len(log)==len(trials('matched'))//2
for (label,row),(mode,r,target,p,y,slope) in zip(trials('matched',True)[::2],log):
 assert (mode,r,target,p)==(row[1],row[7],row[9],row[8])
 meta.setdefault(label,{})[str(int(mode))]=(target,p,y,slope)
def momentum(label,m):
 target,p,estimate,slope=meta[label][m]
 p0=meta[label]['0'][1]
 row=raw[label][m]
 out=dict(carrier=p,estimated=estimate,derivative=slope,target=target)
 for field in ['start','end']:
  v=row[field]
  out[field]=dict(V=v['V'],Q=v['Q'],J=v['J'],P2=v['P2'],P4=v['P4'],P2_per_Q=v['P2']/v['Q'],
       P4_per_Q=v['P4']/v['Q'],kinetic=p0+(v['V']-target)/slope)
 return out
data={k:{m:momentum(k,m) for m in v} for k,v in raw.items()}
allcases={}
for label,record in data.items():
 for m,values in record.items():
  for key in ('V','kinetic','P2_per_Q','P4_per_Q','J'):
   values['delta_'+key]=values['end'][key]-record['0']['end'][key]
   values['initial_'+key]=values['start'][key]-record['0']['start'][key]
for speed in (0,25,-25,50,-50,65,-65):
 rows={}
 for mode in ('1','2','4'):
  dv=[data[f'{r}/{speed}'][mode]['delta_V'] for r in (1,2)]
  rows[mode]=dict(values=dv,relative=relative(*dv))
 if speed:rows['uniform_ratio']=[abs(x/y) for x,y in zip(rows['4']['values'],rows['1']['values'])]
 print(speed,rows)
 allcases[speed]=rows
s=dict(max_initial=max(abs(v['initial_V']) for row in data.values() for v in row.values()),
 max_solver_discrepancy=max(abs(v['start']['V']-v['estimated']) for row in data.values() for v in row.values()),
 max_uniform=max(r for speed,w in allcases.items() if speed for r in w['uniform_ratio']))
print(s)
Path('comparison.json').write_text(json.dumps(dict(momentum=data,pairs=allcases,summary=s),indent=1))
