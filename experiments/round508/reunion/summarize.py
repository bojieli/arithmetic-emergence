import csv,numpy as np
rows=[{k:(x if k in ['key','style'] else float(x)) for k,x in r.items()} for r in csv.DictReader(open('score.csv'))]
def primary(key='e150',m=41):
 return [r for r in rows if r['m']==m and r['key']==key and r['v']>0 and not r['style'].startswith('clip')]
def pair(r,k):
 return [x for x in rows if all(r[c]==x[c] for c in ('w','style','v','T','h','dt')) and x['m']==41 and x['key']==k][0]
for k in ['track','e150','e100']:
 combos={}
 for r in primary(k):
    label=(r['style'],r['T'],r['v'],r['dt'],r['h'])
    combos.setdefault(label,[]).append(r)
 for name,group in combos.items():
    if len(group)!=2:continue
    maxdiff=lambda f:max(abs(f(r)) for r in group)
    dx=abs(group[0]['vmax']-group[1]['vmax'])
    print(k,*name,'speed mismatch',f'{dx:.6g}','end',*[f"{r['end']*100:.3f}" for r in group],'avg',*[f"{r['avg']*100:.3f}" for r in group],'trackEnd',*[f"{r['trackEnd']*100:.3f}" for r in group],'xrel',f"{maxdiff(lambda r:r['xrel']):.4g}",'vfin',f"{maxdiff(lambda r:r['reunionVmax']):.4g}")
for key in ['track','e150','e100']:
 a=primary(key)
 for field in ['maxStep','minAll','reunionVmax','E']:
    print(key,field,min(r[field] for r in a),max(r[field] for r in a))
 print(key,'worst filter shift percentage points',100*max(abs(r['end']-pair(r,key)['end']) for r in rows if r['key']==key and r['style'] in ('local','lab','open') and abs(r['v'])==.02))
 print(key,'worst track/origin difference percentage points',100*max(abs(r['end']-r['trackEnd']) for r in a if r['style'] in ('local','lab','open') and abs(r['v'])==.02))
neg=[r for r in rows if r['v']<0 and r['m']==41]
print('worst parity error on endpoint ratio',max(abs(r['end']-pair(dict(r,v=-r['v']),r['key'])['end']) for r in neg))
