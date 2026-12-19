from invert import *
import json
path=Path('../../round563/compact')
q=np.load(path/'blind.npz')['raw']
cases=json.load(open(path/'sealed.json'))['cases']
L,R=(np.array([complex(*b[k]) for b in cases]) for k in ('left','right'))
y=np.array([float(row['true']) for row in csv.DictReader(open(path/'scores.csv')) if row['method']=='variance_diff2'])
M=model(Path('../dev'))
for mode,args in modes():
 p=np.array([fit(q[...,k],*M,*args) for k in range(5)])
 a,b,w=p[:,0],p[:,1],p[:,3]
 print(mode,max(abs(a-L)),max(abs(b-R)),max(abs(w-y)))
