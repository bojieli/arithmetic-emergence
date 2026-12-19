from run import *
d=evaluate('--partial' in sys.argv)
for group in ['primary','weak','strong','amplitude','anchor','long','finer','free']:
 z=[r for r in d['rows'] if r['group']==group]
 if not z:continue
 print(group,len(z))
 for n in (1,2,4,8,16):
    a=[r for r in z if r['n']==n]
    if not a:continue
    if group=='free':
        print(n,maxabs(s['correction'] for r in a for s in r['history']),max(t['estimates']['free']['relative'] for t in a))
        continue
    vals=lambda t:[r[t] for r in a]
    print(n,'gain',span(vals('gain')),'sign',span(vals('sign')),'vs neutral',span([r['estimates']['improved']['vs_neutral'] for r in a]),'order',span([r['exponents']['improved'] for r in a if 'exponents' in r]) if any('exponents' in r for r in a) else '-')
if d['anchors']:print('anchors',max(r['error'] for r in d['anchors']))
for key in ('calibration','peak','action','local_relative','transfer_relative','uniform'):
 z=[r['accuracy'][key] for r in d['rows'] if r['accuracy'][key] is not None]
 if z:print(key,max(z))
