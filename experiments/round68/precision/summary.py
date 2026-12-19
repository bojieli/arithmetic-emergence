"""Aggregate fixed masks, preserving signal and trigger outcomes as distinct quantities."""
from run import *
z=json.loads(Path('results.json').read_text())['panels']
lines=['# Effect of forecast precision','','In the precision sweep only the forecast passed to the controller is altered. The half variants separately reduce the amplitude of the b input. Each carrier case uses four nonzero first messages and four observations. Prim refers to +42. The step suffix gives fractional bits in the absolute rounding grid. The bias suffix specifies half a step of systematic error at that precision. Old and new refer to solitary controls. With controls includes pre-write, old-only and solitary-second success for the same input at that time. Joint applies spatial criteria. Blank records a driven field with no carrier.','','| Variant | Pre /4 | Prim /4 | Direct /16 | With controls /16 | Joint /16 | Old /16 | New /16 | Blank /16 |','|---|---:|---:|---:|---:|---:|---:|---:|---:|']
for p in z[:7]:
 r,b=p['summary'];v=[r['label'],*[r[k] for k in ('pre','primary','correct','controlled','joint','old','solitary')],b['correct']]
 lines.append('| '+' | '.join(map(str,v))+' |')
lines+=['','## Detector events','','Counts are cell events across all five scan settings and all histories on each background. Silent includes ticks with no applied input, including the no-write subset in the last column. The half-off comparator has no trigger. The bias trials have no inputs.','','| Variant | Background | In support | Missed | Outside on b | On a | Silent | No-write subset |','|---|---|---:|---:|---:|---:|---:|---:|']
for p in z:
 if p['rule']==6:continue
 for q in p['summary']:
  vals=[q['label'],'blank' if q['blank'] else 'carrier',*[q[k] for k in ('true','missed','b_outside','a_false','silent_false','silent_only')]]
  lines.append('| '+' | '.join(map(str,vals))+' |')
Path('counts.md').write_text('\n'.join(lines)+'\n')
# Supplementary disk perturbation diagnostics, compared with exact full-strength primary.
reference={tuple(map(int,h[:4])):u for h,u in read('../../round67/autonomous/1-35.bin')}
out=[]
for i in range(1,5):
 records=[]
 for h,p in read(f'{i}.bin'):
  key=tuple(map(int,h[:4]))
  if key[0] or key[2] or key[3]==212:continue
  q=reference[key]
  dev=math.sqrt(sum(abs(x-y)**2 for x,y in zip(p,q))/sum(abs(y)**2 for y in q))
  records.append(dict(a=key[1],t=key[3],relative=dev))
 assert len(records)==16
 row=dict(variant=labels[i],maximum=max(x['relative'] for x in records),median=statistics.median(x['relative'] for x in records));print(row)
 row['records']=records;out.append(row)
Path('drift.json').write_text(json.dumps(out,indent=1)+'\n')
