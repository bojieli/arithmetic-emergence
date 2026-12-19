from run import *
def summarize(z):
    for n in (32,48,60):
        a=[r for r in z if r['n']==n]
        if not a:continue
        o=[r for r in a if r['i']==0]
        r,t,p,S,ds,H,dh=get(n)
        q=measure(n,0)
        if not q:continue
        A=q[0][0]
        one=[abs(x[1]/c-1) for x,c in zip(A,[S,H,S,H])]
        print(n,'one period',one,'H/S',H/S)
        print('largest absolute launch error',max(abs(complex(*x['obs'][0])) for x in a))
        print('reconstruction',max(x['reconstruction'] for x in a),'midpoint',max(x['convergence'] for x in a))
        for law in (0,2,3):
            B=[x for x in a if x['i']==law]
            if not B:continue
            print('gain',law,'resolved',sum(bool(x['resolved']) for x in B),'max error',max(x['err'] for x in B),'fixed',max(x['fixederr'] for x in B))
        print('full individual ratios')
        for x in o:
            print(n,x['a'],x['k'],*[format(x[u] or 0,'.7g') for u in ('measured','floor','err','fixederr')])
if __name__=='__main__':
    if '--partial' in sys.argv:summarize(sum([evaluate(n) for n in [32,48,60]],[]))
    else:summarize(json.loads(Path('results.json').read_text()))
