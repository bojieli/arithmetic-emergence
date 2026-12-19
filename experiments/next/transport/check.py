"""Numerical regression of geometric shift and finite-time analytic control."""
import csv, pathlib, math
rows=list(csv.DictReader(pathlib.Path(__file__).with_name('wave.csv').open()))
assert len(rows)==72
hi,lo={},{}
errs=[]
for r in rows:
    d,c,T=int(r['design']),int(r['cycles']),float(r['T'])
    p=float(r['target_prob'])
    f=float(r['translation_fidelity'])
    assert abs(float(r['mass'])-1)<2e-8
    if T==0:
        assert abs(float(r['mean'])-c)<1e-8
        if d==0 and c==3:assert p<.07 and f<.09
    if d==1:
        q=0 if T==0 else (math.pi**2/(T*T+math.pi**2))*math.sin(math.hypot(T,math.pi)/2)**2
        errs.append(abs(p-(1-q)**(2*c)))
        assert abs(p-f)<1e-8
    data=hi if int(r['n'])==256 else lo
    data[d,c,T]=(p,f,float(r['mean']))
assert hi.keys()==lo.keys()
gap=max(abs(x-y) for k in hi for x,y in zip(hi[k],lo[k]))
print('Largest control analytic discrepancy',max(errs),'largest two-grid difference in P, F, mean',gap)
assert gap<1e-5 and max(errs)<2e-8
