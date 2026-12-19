from pathlib import Path
import json
rows=json.loads(Path('results.json').read_text());d={(r['i'],r['j'],r['k']):r for r in rows}
for k in range(5):
    w=[r for r in rows if r['k']==k];a=[r for r in w if r['i'] in {0,2}]
    b=[r for r in w if r['i'] in {1,3}]
    c=[r for r in w if r['i']==0]
    print(k,'scale1',d[0,3,k]['scale'],'endpoint1',d[0,3,k]['end'],'floor',w[0]['floor'],'smallest ratio',min(r['scale']/r['floor'] for r in w))
    for label,group in [('normal',c),('nonzero',a),('zero',b)]:print(label,'max. err',max(x['err'] for x in group),'passes',sum(x['passed'] for x in group),'resolved',sum(x['resolved'] for x in group))
    print('phase effect',max(abs(d[i,j,k]['end']-d[i,h,k]['end'])/d[i,j,k]['scale'] for i in (0,2) for j,h in ((3,10),(7,11))))
    if k<3:print('max amp',max(r['amp'] for r in w))
print('phase max',max(abs(v) for r in rows if r['k']<4 for v in r['obs']))
print('passed',sum(x['passed'] for x in rows),'resolved',sum(x['resolved'] for x in rows))
