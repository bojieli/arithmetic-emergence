from run import *
for file in ('results','joint','spacing'):
 ds=json.loads(Path(file+'.json').read_text())
 for actual in (True,False):
  members=[d for d in ds if (d['mask']==15)==actual]
  for stride in ((1,2) if file=='spacing' else (1,)):
   val=[dict(rows=[r for r in d['rows'] if r.get('stride',1)==stride]) for d in members]
   modes=('scheduled','causal') if file=='results' else (('frame','pooled','balanced') if file=='joint' else ('balanced',))
   for mode in modes:
    for level in BIN:
     counts=stats(val,mode,level)
     if not actual:counts={k:counts[k] for k in ('total','active')}
     print(file,'whole' if actual else 'omissions',stride,mode,level,counts)
for d in ds[:6]:
 r=[row['balanced']['t'] for row in d['rows'] if row['stride']==2 and row['noise']==0]
 print('time',d['N'],4*d['M'],min(r),max(r))
