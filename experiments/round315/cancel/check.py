from run import *
def checks(rows):
    for n in (32,48,60):
        a=[x for x in rows if x['n']==n]
        if not a:continue
        schedule=json.loads(Path(f'schedule{n}.json').read_text())
        q=max(x['qdiff'] for x in a);u=max(x['udiff'] for x in a)
        print(n,'energy',q,u,'passes',q<1e-10 and u<1e-10,'quadrature change',max(x['convergence'] for x in a))
        for i in range(4):
            b=[x for x in a if x['i']==i]
            if not b:continue
            if i==0:
                for x in b:
                    d=schedule[x['j']];p0=complex(*d['prediction'])/complex(*d['ref'])
                    err=abs(p0-complex(*x["pred"]))
                    if err>1e-12:print("cross-platform forecast difference",n,x["j"],err)
                    assert err<1e-10
                    assert (abs(p0-complex(*x["obs"]))<1e-3)==x["passed"]
                    if x['name']=='null':
                        prior=x['prior_null'];obs=x['obsabs'];f=x['floor']
                        print('null',x['D'],x['obs'],'ref phase',prior,'improvement',prior/obs,'passes',prior>.01 and prior>10*obs,'resolved',None if f is None else obs>f)
            print('law',i,'max error',max(x['err'] for x in b),'pass',sum(x['passed'] for x in b),'resolved scale',sum(x['floor'] is not None and x['floor']<1e-3 for x in b))
if __name__=='__main__':
    if '--partial' in sys.argv:checks(sum([evaluate(n) for n in (32,48,60)],[]))
    else:checks(json.loads(Path('results.json').read_text()))
