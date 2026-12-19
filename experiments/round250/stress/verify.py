import json
def read(name):return json.load(open(name+'.json'))
s=read('results')
assert s['counts']['energy']==1768 and s['counts']['total free']==440
for k,v in s['worst'].items():
 if k in ['omitting normalization','ignoring source']:assert v>.4
 else: assert v<(1e-6 if k=='velocity' else 1e-9)
m=read('superposition')
assert len(m)==44 and all(max(z['balance'],z['energy'])<1e-9 for z in m)
a=[x for z in m for x in z['samples']]
assert len(a)==220 and min(x[0] for x in a)>=0 and max(x[1] for x in a)<1e-9 and min(x[2]for x in a)<-1
f=read('flow')
assert len(f)==6 and max(abs(x['density'])for x in f)<1e-12 and abs(f[0]['ratio'])>.05
assert all(abs(x['reconstructed']-x['flux'])<2e-12 for x in f)
e=read('exchange')
assert len(e)==450 and all(x['source']>0 and x['pole']>.039 and x['defect']<1e-9 for x in e)
assert all(abs(x['binding']-1)<.001 and abs(x['light']-2)<.00001 for x in e if x['e']==1/256)
