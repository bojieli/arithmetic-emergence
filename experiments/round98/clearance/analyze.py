from reduce import *
src=Path('../../round96/core')
def run():
 ctrls=[read(src/f'reference{i}.txt',26) for i in (1,0)]
 d={i:read(f'packet{i}.txt',30) for i in (0,1,2) if Path(f'packet{i}.txt').exists()}
 out=dict(audit=audit(),experiments={i:analysis(v,i) for i,v in d.items()})
 e=out['experiments']
 for i,v in d.items():
  if i<2:e[i]['matched']=compare(v,ctrls[i],113)
  if (src/f'packet{i}.txt').exists():
   a=read(src/f'packet{i}.txt',30)
   e[i]['change']=v[-1][25]/v[0][24]-a[-1][25]/a[0][24]
 if 1 in d:
  w=e[0]['samples'][-1]
  out['calibrated']=all(max(e[i]['matched'].values())<.01 for i in (0,1)) and w['J']<.3 and w['signal']<.25
  if (src/'packet3.txt').exists():
   a=read(src/'packet3.txt',30)
   out['outer_change']=d[1][-1][25]/d[1][0][24]-a[-1][25]/a[0][24]
   out['sensitive']=max(abs(out['outer_change']),abs(e[1]['change']))>.05
 if 2 in d:
  assert all(x[1:]==y[1:] for x,y in zip(d[1][:452],d[2][:452]))
  out['taper_loss']={name:(d[1][452][i]-d[2][452][i])/d[1][0][24] for name,i in [('J',24),('core',25)]}
 return out
if __name__=='__main__':
 a=run();Path('results.json').write_text(json.dumps(a,indent=2)+'\n')
 for i,e in a['experiments'].items():print(i,e.get('matched'),e['samples'][-1],e['quarter'][-1])
 print({k:v for k,v in a.items() if k not in ('audit','experiments')})
