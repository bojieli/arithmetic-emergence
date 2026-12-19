import csv,itertools,sys
from math import sqrt
from pathlib import Path
label=sys.argv[1] if len(sys.argv)>1 else ''
with open(label+'traces.txt') as f:
 rows=[{x:float(y) for x,y in r.items()} for r in csv.DictReader(f,delimiter=' ')]
cases={int(k):list(v) for k,v in itertools.groupby(rows,key=lambda r:r['id'])}
def summarize(case):
 a,b=case[0],case[-1]
 def span(k):return (min(row[k] for row in case),max(row[k] for row in case))
 dm=max(abs(row['mass']-1) for row in case)
 de=max(abs(row['energy']+row['flux']-a['energy']) for row in case)/abs(a['energy'])
 dw=abs(1+b['phase']/b['t']/a['mu'])
 core_min=span('core')[0]
 ref=sqrt(a['rms']**2+4*b['t']**2*a['K']) if a['mode']==4 else 0.
 return [*[a[k] for k in 'id N c R h sigma mode bc'.split()],dm,de,dw,*span('rms'),core_min,b['core'],span('fidelity')[0],span('center')[0]/a['center'],span('center')[1]/a['center'],b['flux'],ref]
def emit(out,args):print(*[format(x,'.8g') for x in args],file=out)
with open(label+'summary.txt','w') as out:
 print('id N c R h sigma mode bc dm de dw rmsmin rmsmax coremin coreend fidelitymin centerlo centerhi outgoing freeRMS',file=out)
 for case in cases.values():emit(out,summarize(case))
with open(label+'compare.txt','w') as out:
 print('id reference max_abs_core_change max_abs_rms_change max_abs_fidelity_change max_abs_phase_change',file=out)
 for i,case in cases.items():
  a=case[0]
  for j,ref in cases.items():
   b=ref[0]
   if i>j and all(a[k]==b[k] for k in ['N','mode','c']):
    emit(out,[i,j,*[max(abs(x[k]-y[k]) for x,y in zip(case,ref)) for k in ['core','rms','fidelity','phase']]])
    break
