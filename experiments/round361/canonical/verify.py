import numpy as np,json
d=np.loadtxt('finite.txt')
assert d.shape==(40,11)
assert np.isfinite(d).all()
roots=json.load(open('candidates.json'))
for r in (1,2):
 print('selected',r,roots[str(r)][0])
 u=d[(d[:,0]==r)&(d[:,3]<.03)]
 assert len(u)==5 and u[:,8].max()<.02
 print('response errors',u[:,8])
assert d[:,9].max()<.001
print('max energy and peak',d[:,9:].max(axis=0))
s=json.load(open('static.json'))
print('small-step static abs cubic + force coefficient errors',
 max(abs(c-a-b)for a,b,h,c,g,*_ in s['coefficients']if h==.005),
 max(abs(g+a+b)for a,b,h,c,g,*_ in s['coefficients']if h==.005))
m=json.load(open('modes.json'))
print('largest secular error',max(q['error']for v in m.values()for q in v['tests']))
