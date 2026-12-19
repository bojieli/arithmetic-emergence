import numpy as np,json
v=json.load(open('results.json'));z=v['rows']
methods=['speed','direct','scalar','shape','conditioned']
def summarize(tag,group):
    if not group:return
    print(tag,len(group),sum(a['confined'] for a in group),'min signal',min(a['metrics']['min_point'] for a in group))
    for method in methods:
        d=[abs(a['ratios'][method]-a['ratios']['freq']) for a in group]
        print(method,np.median(d),np.max(d),sum(x<abs(a['ratios']['speed']-a['ratios']['freq']) for x,a in zip(d,group)))
control=[x for x in z if x['group']=='control' and x['k']]
free=[x for x in z if x['group']=='free' and x['k']]
main=[x for x in z if x['group'] not in ('control','free') and x['k']]
summarize('main',main)
summarize('R20', [x for x in main if x['R']==20])
summarize('baseline',control)
summarize('free',free)
for x in z:
 if x['group']=='control' and x['k'] in (0,.15):print(x['name'],x['ratios'],x['metrics'])
for method in methods[1:]:
 entries=[(a['name'],abs(a['ratios'][method]-a['ratios']['freq'])-abs(a['ratios']['speed']-a['ratios']['freq'])) for a in main]
 print(method,'worst relative to speed-only',sorted(entries,key=lambda x:-x[1])[:3])
for tag in set(a['group'] for a in z):
 group=[x for x in main if x['group']==tag]
 if group:print(tag,[(k,round(np.median([abs(a['ratios'][k]-a['ratios']['freq']) for a in group]),6)) for k in methods])
