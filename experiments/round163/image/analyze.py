from reduce import *
def read(path):return json.loads(Path(path).read_text())
def get(i):
 cfg=read('inputs.json')[i//2];rows=list(struct.iter_unpack('<7d',Path(f'forecast{i}.bin').read_bytes()))
 assert len(rows)==42*4*len(cfg['d'])
 out={}
 for j,d in enumerate(cfg['d']):
  parts=[prediction(rows[k:k+42]) for k in range(42*4*j,42*4*(j+1),42)]
  out[d]={k:v for k,v in zip(('central','left','right','far'),parts)}
  out[d]['total']={name:sum(p[name] for p in parts) for name in ('dv','dx','gradient')}
 return out
def main():
 cfg=read('inputs.json')
 records={i:get(i) for i in range(2*len(cfg)) if Path(f'forecast{i}.bin').exists()}
 measured500,measured600=read('n500.json')['cases'],read('n600.json')['cases']
 raw=[p for y in records.values() for d,c in y.items() for z,p in c.items() if z!='total']
 checks={k:max(abs(r[k]) for r in raw) for k in ('leak','drift','continuity')}
 trials=[];comparisons=[]
 for i,c in records.items():
  for d,y in c.items():
   active=cfg[i//2];n=active['side']
   out=dict(side=n,case=i,law=i%2,q=active['q'],d=d)
   for mode,r in y.items():out[mode]=r['dv']*.032**2
   if i<8 or i>=24:
    old=measured500 if i<8 else measured600
    prev=old[str(i if i<8 else 4+i%2)]['dv'][str(d)]
    static=old[str(i%2)]['dv'][str(d)]['response']
    out['measured']=prev['response'];out['validation']=abs((out['measured']-out['total'])/static)
   trials.append(out)
   if i>=24 or 16+i%8 not in records or 16+i%2 not in records:continue
   ref=records[16+i%2][d]['central']['dv']
   big=records[16+i%8][d]['central']['dv']
   for mode,r in y.items():out[mode+'_relative']=r['dv']/ref
   out['central_discrepancy']=abs((y['central']['dv']-big)/ref)
   out['image_contribution']=out['total_relative']-out['central_relative']
   out['remove_left']=out['total_relative']-out['left_relative']
   comparisons.append(out)
 summary={}
 if comparisons:
  for n in [500,600,750]:
   w=[x for x in comparisons if x['side']==n]
   if not w:continue
   summary[n]=dict(count=len(w),central_max=max(x['central_discrepancy'] for x in w),
    central_fail=sum(x['central_discrepancy']>=.05 for x in w),
    image_max=max(abs(x['image_contribution']) for x in w),
    image_above_1pct=sum(abs(x['image_contribution'])>=.01 for x in w),
    far_max=max(abs(x['far_relative']) for x in w))
 matched=[x['validation'] for x in trials if 'validation' in x]
 if matched:checks['validated']=sum(x<.005 for x in matched);checks['target']=len(matched);checks['max_scaled']=max(matched)
 for x in trials:
  if x['d']==-30 and x['side']==500 and 'remove_left' in x:
   print(x['case'],*[round(x[k],6) for k in ('total_relative','central_relative','left_relative','right_relative','far_relative','remove_left')])
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(cases=records,checks=checks,summary=summary,trials=trials),indent=2)+'\n')
if __name__=='__main__':main()
