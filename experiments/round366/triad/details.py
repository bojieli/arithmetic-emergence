from run import *
v=json.load(open('results.json'))
for folded in (True,False):
    tests=[x for x in v['tests'] if x['folded']==folded and x['name']!='static']
    print('folded',folded)
    for key in ('max_error','max_spread','triplet','complete'):
        x=max(tests,key=lambda t:t[key]);print(key,x['label'],x['name'],x[key])
    for i,d in enumerate(plan):
        if d['name']!='driven' or (d['e']<0)!=folded:continue
        z=v['details'][str(d['label'])+'-driven'];s=sum(d['angles'])
        print(d['q'],'work',*[format(x,'.7g') for x in z[0]['values']],'D',s,
              'delta',max(abs(x['ratio_all']-s) for x in z if x['keep']))
