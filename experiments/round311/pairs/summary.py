from run import *
rows=json.loads(Path('results.json').read_text())
for g in (None,0,2,3):
    print('law',g)
    for n in (32,48,60):
        z=[x for x in rows if (x['i']==g or g==None) and x['n']==n]
        assert z
        print(n,'resolved',sum(x['resolved'] for x in z),'pass',sum(x['resolved'] and x['err']<.05 for x in z),'floor',max(x['floor']/x['peak'] for x in z),'err',max(x['err'] for x in z),'frozen',max(x['fixederr'] for x in z),'reconstruction',max(x['reconstruction'] for x in z),'convergence',max(x['convergence'] for x in z))
z=[x for x in rows if x['n']==60 and x['i']==0 and x['a']==1]
print('n60 combined',[(x['measured'],x['peak'],x['floor']) for x in z[2:]])
print('main fixed fails',sum(x['fixederr']>=.05 for x in rows if x['i']==0))
print('max leakage',max(abs(complex(*x['obs'][0])) for x in rows))
print('nonpasses',[(x['i'],x['a'],x['n'],x['k'],x['err']) for x in rows if not (x['resolved'] and x['err']<.05)])
