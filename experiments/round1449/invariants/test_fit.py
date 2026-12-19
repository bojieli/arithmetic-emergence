from score import evaluate,fit
import numpy as np
rng=np.random.default_rng(199)
x=rng.normal(size=(8,2,2))
y=x@rng.normal(size=(2,120))
rows=evaluate(x,y,range(8),1,.125)
assert len(rows)==16 and all(r['passed'] and r['both']<1e-12 for r in rows)
assert fit(np.ones((7,2)),y[:7,0],x[7]) is None
print('16 exact linear recoveries and singular rejection')
