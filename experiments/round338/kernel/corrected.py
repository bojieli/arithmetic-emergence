import json
from pathlib import Path
from fractions import Fraction
data=json.loads(Path('results.json').read_text())
proof=json.loads(Path('exact.json').read_text())
a=float(Fraction(proof['original_claim']))
b=float(Fraction(proof['mixed']['third']))
out=[]
for check in data['checks']:
    if check['h']!=1:continue
    n,A=check['n'],check['A']
    ratios=[]
    for h in (2,4):
        def ratio(name):return complex(*next(x for x in data['ratios'] if x['n']==n and x['A']==A and x['h']==h and x['name']==name)['obs'])
        ratios.append(abs(ratio('mixed')/ratio('full')-1))
    def pred(name):return complex(*next(x for x in data['rows'] if x['n']==n and x['A']==A and x['h']==1 and x['drop']==0 and x['name']==name)['pred'][-1])
    d=pred('mixed')/pred('full');e=complex(*check['ratio'])
    assert abs(e-a)==check['discriminant']
    out.append(dict(n=n,A=A,measured=check['ratio'],forecast=[d.real,d.imag],original=abs(e-a),corrected=abs(e-b),finite=abs(e-d),matched_routes=ratios))
Path('corrected.json').write_text(json.dumps(out,indent=2)+'\n')
print('Maximum mixed vs full route difference',max(max(x['matched_routes']) for x in out))
for k in ('original','corrected','finite'):print(k,min(x[k] for x in out),max(x[k] for x in out))
