import numpy as np
d=np.loadtxt('source.csv',delimiter=',')
assert d.shape==(856*6*3,10)
assert (d[:,8]==d[:,9]).all()
for j in range(3):
    y=d[(d[:,4]==1)&(d[:,5]==j)]
    assert len(y)==856
    g=y[:,6]/y[:,7]
    if j==0:assert abs(g-1).max()<1.e-10
    else:assert g.min()>1.5
rows=open('phase.txt').readlines()
assert len(rows)==24
for row in rows:
    q,name,dt,s,err,hits=row.split()
    assert float(s)>1.e-12
    if name=='broken':assert int(hits)==0
    else:assert int(hits)==16 and float(err)<1.e-8
print('All 15408 source predictions and 384 phase tests checked')
