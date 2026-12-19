import json,sys
a=json.load(open((sys.argv[1] if len(sys.argv)>1 else '')+'summary.json'))
b=[x for x in a if x['target']<5];s=[x for x in a if x['target']==5]
def passed(x):
    ev=x['clock']['event']
    return x['clock']['label']==x['target'] and x['clock']['wrong']==0 and x['minRotation']>0 and max(map(abs,x['microSpeed']))<1 and ev['ageError']<.01 and min(ev['enclosed'],ev['intensity'])>=.5 and x['peakDeviation']<1
print('total',len(a),'active',len(b),'pass',sum(passed(x)for x in b),'silent',sum(not x['clock']['wrong']for x in s),'out of',len(s))
for k in ['clock','strict','neutral']:
    print(k,'active correct triples',sum(x[k]['label']==x['target']for x in b),'wrong',sum(x[k]['wrong']for x in a),'control triggers',sum(x[k]['label']!=5 for x in s))
for k in ['peakDeviation','peakContrast','minPeak','drift','balance','minRotation','negative']:
    v=[x[k] for x in b];print(k,min(v),max(v))
for k in ['speed','microSpeed']:
    v=[y for x in b for y in x[k]];print(k,min(v),max(v))
for k in ['minMargin','tripleFloor','longest']:
    v=[x['clock'][k] for x in b if x['clock']['event']];print(k,min(v),max(v))
for k in ['time','ageError','relativePeak','enclosed','intensity']:
    v=[x['clock']['event'][k]for x in b if x['clock']['event']];print(k,min(v),max(v))
print('misses',[(x['job'][2:4],x['clock']['label']) for x in b if not passed(x)])
