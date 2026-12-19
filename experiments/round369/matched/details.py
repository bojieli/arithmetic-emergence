import json,statistics as st
d=json.load(open('results.json'))
z=[x for x in d['records'].values() if x['j']==2]
for c in z:
 print(c['name'],'late local ranges')
 for k in ('W','phase_ratio','residual','acceleration'):
    print(k,*[f(a[k] for a in c['windows']) for f in [min,max]])
 print('matched',c['predicted'],'speed residual',c['late']['residual'])
for key,v in d['comparisons'].items():
 print('comparisons',key)
 for a,b in [('light','control'),('light','heavy'),('control','heavy')]:
    pairs=[x for x in v['pairs'] if x['groups']==[a,b]]
    if not pairs:continue
    err=[x['d_phase'] for x in pairs]
    print(a,b,len(pairs),min(err),st.median(err),max(err))
    best=min(pairs,key=lambda x:abs(x['speeds'][0]-x['speeds'][1]))
    print('closest',best)
print('stationary check',max(abs(x['rest_check']) for x in z))
for method in z[0]['predicted']:
 print(method,st.median(abs(x['predicted'][method]-x['late']['point_ratio']) for x in z))
