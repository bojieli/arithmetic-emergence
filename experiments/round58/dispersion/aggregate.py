from run import *
from bands import generate
from collections import Counter
import sys
def summarize(src):
 data=json.loads(Path(src).read_text())
 verify('band_freeze')
 alt=json.loads(Path('bands.json').read_text())
 assert alt==generate()
 alt={(s['speed'],s['axis'],s['R'],s['j']):s for s in alt}
 out={}
 for label in ['all','wide','20','30','43','50','W','X','diagonal','R4','R5','R6','R8','R10','pilot']:
  rows=[];signed=[];g=[]
  for p in data['runs']:
   if label.isnumeric() and int(label)!=p['nominal']:continue
   if label in ['W','X','diagonal'] and ['W','X','diagonal'][p['axis']]!=label:continue
   def valid(R):return not (label=='wide' and R<6 or label.startswith('R') and int(label[1:])!=R)
   for z in p['signs']:
    if valid(z['R']):signed.append(z['diagnostics'])
   for q in p['cases']:
    if q['j']<2 and not (label=='pilot' and q['j']==1):continue
    if not valid(q['R']) or label=='pilot' and q['j']!=1:continue
    if not q['usable']:continue
    m=alt[p['nominal'],p['axis'],q['R'],q['j']]
    c,t=q['phases']
    vals={}
    for k in ['scalar','projected','exact']:
     err=t['obs']['rate']/m[k]-1
     vals[k]=dict(error=err,passed=c['passes']['contracted'] and abs(err)<.001 and abs(t['obs']['rate']-m[k])<abs(t['obs']['rate']-q['pred'][1]['rest']['rate']))
    vals['change']=abs(c['obs']['rate']/q['pred'][0]['rest']['rate']/(t['obs']['rate']/q['pred'][1]['rest']['rate'])-1)
    vals['axis']=p['axis'];vals['cases']=q
    rows.append(vals)
  if not rows and not signed:continue
  a=dict(usable=len(rows))
  if rows:
   a['bands']={k:dict(passed=sum(x[k]['passed'] for x in rows),mae=statistics.fmean(abs(x[k]['error']) for x in rows),max=max(abs(x[k]['error']) for x in rows)) for k in ['scalar','projected','exact']}
   a['differential']=dict(mean=statistics.fmean(x['change'] for x in rows),max=max(x['change'] for x in rows),under=sum(x['change']<.001 for x in rows))
   a['individual']={k:[sum(x['cases']['phases'][i]['passes'][k] for x in rows) for i in range(2)] for k in ['contracted','kinematic','plane','fixed']}
  if label!='pilot':
   a['decoding']={}
   names=sorted(set(k for ref in signed for k in ref))
   for name in names:
    scored=[q[name] for q in signed if name in q]
    if scored:a['decoding'][name]=dict(total=len(scored),sparse=sum(all(r['sparse']) for r in scored),continuous=sum(r['late']==121 for r in scored),min_late=min(q['late'] for q in scored),mean_late=statistics.fmean(q['late']/121 for q in scored))
  out[label]=a
 return out
if __name__=='__main__':
 data=Path('results.json') if Path('results.json').exists() else Path('partial.json')
 summary=summarize(data)
 data.with_name('diagnostics_'+data.name).write_text(json.dumps(summary,indent=2)+'\n')
 for name,q in summary.items():
  if 'bands' in q:print(name,q['usable'],*[x['passed'] for x in q['bands'].values()],q['individual']['contracted'],q['differential']['under'])
