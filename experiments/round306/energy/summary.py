from run import *
data=json.loads(Path('results.json').read_text())
matched=json.loads(Path('paired.json').read_text())
hp=json.loads(Path('corrected.json').read_text())
for n in (48,60):
    z=[x for x in data if x['n']==n]
    print(n,'total',len(z),'passes',sum(x['passed'] for x in z),'scale resolved',sum(x['scale_resolved'] for x in z),'resolved passes',sum(x['passed'] and x['scale_resolved'] for x in z))
    for k in range(5):
        q=[x for x in z if x['k']==k]
        h=[x['corrected'] for x in hp if x['n']==n and x['k']==k]
        p=[x['paired'] for x in matched if x['n']==n and x['k']==k]
        print(n,k,'raw max/paired/hp',max(x['err'] for x in q),max([0]+p),max([0]+h),'amplitude',max(x['amp'] or 0 for x in q),
              'failed',[(x['i'],x['j']) for x in q if not x['passed']],'unresolved',[(x['i'],x['j']) for x in q if not x['scale_resolved']])
