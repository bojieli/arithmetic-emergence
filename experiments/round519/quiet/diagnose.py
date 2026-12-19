import csv, numpy as np
src=list(csv.DictReader(open('grid.csv')))
codes=sorted(set(r['code'] for r in src))
def array(name):
 return np.array([[float(r[name]) for r in src if r['code']==c] for c in codes])
for key in ['end','mean','worst']:
 q=array(key);print(key,'range and correlation',q.min(axis=0),q.max(axis=0),np.corrcoef(q.T)[0,1], 'both pass',np.mean(np.max(abs(q),axis=1)<.1))
for a in [.05,.075,.1,.15]:
 flags=np.max(abs(np.stack([array(key) for key in ['end','mean','worst']])),axis=(0,2))<a
 print(a,flags.sum(),'of',len(flags),[c for c,b in zip(codes,flags) if b][:10])
score=np.maximum(abs(array('end')),abs(array('mean'))).max(axis=1)+.35*array('worst').max(axis=1)
print('winner',codes[np.argmin(score)],score.min())
