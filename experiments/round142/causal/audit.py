import json
z=json.load(open('summary.json'))['results']
a=[t for t in z if t['want']!=5]
s=[t for t in z if t['want']==5]
def bounds(v):
    return tuple(round(x,10)for x in [min(v),max(v)])if v else ()
print('active',len(a),'control',len(s))
for key in ['speed','flowLimits']:
    print(key,bounds([v for t in a for v in t[key]]))
for key in ['minAngle','minSlack','err','qmin','lastEnclosed']:
    print(key,bounds([t[key]for t in a]))
for k in ['primary','forward','compact']:
    for i in (0,1):
        p=[t[k][i] for t in a]
        print(k,['intensity','neutral'][i],'correct',sum(u['label']==t['want']for u,t in zip(p,a)),'wrong singles',sum(u['wrong']for u in p),
              'silent',sum(t[k][i]['active']==0 for t in s),'enclosed',sum(bool(u.get('retained')) for u in p))
        for stage in ['source','report','available']:
            print(stage,*[(key,bounds([u[stage][key]for u in p if stage in u]))for key in ['time','charge','intensity','peak','ageError']])
        print('stale timing',bounds([abs(u['available']['age']-u['report']['tau'])/u['report']['tau'] for u in p if 'report' in u]))
