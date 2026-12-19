"""Compare the prescribed spherical sensitivity estimates and no shape change."""
import csv
def rows(name):
 with open(name+'.csv') as h:return list(csv.DictReader(h))
pred={(int(d['K']),d['code']):d for f in ['forecast','matched'] for d in rows(f)}
out=[]
for r,m in [(1174,'phase'),(1182,'rate'),(1185,''),(1187,'low')]:
 for k in [1,2]:
  observed={d['model']:d for d in rows(f'score-{r}-{k}')}
  d=observed[m+'vol' if m else 'rest'];p=pred[k,d['model']]
  out.append(dict(run=r,K=k,valid=d['usable'],model=d['model'],peak=d['peak_obs'],expected=p['peak'],whole=d['whole_obs'],pred_whole=p['whole'],rms_rest=observed['rest']['rms'],rms_vol=d['rms'],rms_curv=observed[m+'curv']['rms'] if m else '',phase_max=d['phase_max'],amprms=d['amp_rms']))
with open('summary.csv','w') as t:
 h=csv.DictWriter(t,fieldnames=out[0]);h.writeheader();h.writerows(out)
