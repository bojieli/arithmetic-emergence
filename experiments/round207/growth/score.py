import json
from math import log2
def read(name):return json.load(open(name+'.json'))
keys,pred,weighted=map(read,('key','predictions','weighted'))
rows=sorted(zip(keys,pred,weighted),key=lambda x:tuple(x[0][k] for k in ('L','m','d','wrap')))
def score(row):
    k,p,_=row
    if p['decision'] is None:return 'unresolved'
    return 'correct' if p['decision']==k['d'] else 'wrong'
def summarize(group):
    return tuple(sum(score(r)==s for r in group) for s in ('correct','wrong','unresolved'))
print('correct wrong unresolved')
for tag,items in (('base',rows),('main',[r for r in rows if r[0]['m'] in (1,5)]),('holdout',[r for r in rows if r[0]['m'] not in (1,5)])):
    print(tag,*summarize(items))
    for key in ('L','d','m','wrap'):
        for val in sorted({r[0][key] for r in items}):
            print(key,val,*summarize([r for r in items if r[0][key]==val]))
print('L m d wrap decision ball[4] heat[4] weighted[4]')
for k,p,w in rows:
    q=[log2(a/b) for a,b in zip(w,w[1:])] if w else []
    print(k['L'],k['m'],k['d'],k['wrap'],p['decision'] or '-',*(f'{v:.4f}' for v in p['ball']+p['heat']+q))
