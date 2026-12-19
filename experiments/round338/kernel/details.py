from run import *
v=json.loads(Path('results.json').read_text());summarize(v)
for x in v['ratios']:
    if x['resolved'] and x['h']==2 and x['A']==2e-6:print(x['n'],x['name'],x['obs'])
print('unresolved',Counter((x['name'],x['h']) for x in v['rows'] if not x['resolved']))
print('failed',[(x['i'],x['h'],round(x['err'],6)) for x in v['rows'] if x['passed'] is False])
print('ratio failures',[(x['n'],x['A'],x['name'],x['h'],x['limit']) for x in v['ratios'] if x['resolved'] and (x['limit']>.05 or x['finite']>.05)])
u=json.loads(Path('../../round326/routes/results.json').read_text()) if Path('../../round326/routes/results.json').is_file() else []
for x in v['rows']:
    if x['n']==32 and x['A']==2e-6 and x['name']=='full' and x['h']%2==0 and u:
        w=next(y for y in u if y['n']==32 and y['level']==1 and y['group']=='base' and y['order']==x['h'] and y['drop']==x['drop'])
        print('reference match',x['h'],x['drop'],peak(complex(*a)-complex(*b) for a,b in zip(w['obs'],x['obs'])))
