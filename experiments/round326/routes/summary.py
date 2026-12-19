from run import *
v=json.loads(Path('results.json').read_text())
for n in (32,48):
    r=[x for x in v if x['n']==n]
    print('resolution',n,'resolved',sum(x['resolved'] for x in r),'failed',sum(x['passed'] is False for x in r))
    for group in ('base','triple','reflect','detune+','detune-'):
        q=[x for x in r if x['group']==group and x['resolved']]
        a=[x for x in q if x['drop']==0]
        b=[x for x in q if x['drop']!=0]
        print(group,len(a),max([0]+[x['err'] for x in a]),len(b),max([0]+[x['err'] for x in b]))
    print('low amplitude controls')
    for x in r:
        if x['level']==1 and x['group']=='base' and x['drop']==0:
            print(x['order'],x['floor'],x['den'],x['measured'],x['err'],x['perm'])
print('unresolved',Counter((x['order'],bool(x['drop'])) for x in v if not x['resolved']))
print('intervention fail',[(x['id'],x['order'],x['diff_error']) for x in v if x.get('diff_pass') is False])
print('largest unexpected mask residual by full reference')
key={(r['n'],r['group'],r['level'],r['order']):r['den'] for r in v if r['drop']==0}
print(max(x['measured']/key[x['n'],x['group'],x['level'],x['order']] for x in v if not x['resolved']))
