from run import *
rows=analyze()
for l in (0,2):
 checks=[r for r in rows if r['idx']<3 and r['l']==l and r['probe'] and r['target']==None]
 print('unexpected physical null activations',[(r['a'],r['b'],r['q'],r['d'],r['g'],r['t'],k,abs(r[k])) for r in checks for k in ['neutral','angle','intensity'] if dec(r[k],1e-12)!=None])
for k in ['neutral','shift','angle','intensity']:
 a,b=([r[k] for r in rows if r['idx']<3 and r['l']==l and r['probe'] and r['g']] for l in [0,2])
 print('quotient difference',k,max(abs(x-y) for x,y in zip(a,b)))
for d in [1,2,4,8]:
 samples=[r for r in rows if r['d']==d and r['off'] and r['a']==r['b']==2 and r['g']]
 print('d',d)
 for k,j in [('mean',0),('shift',4)]:
  odd=[]
  for l in range(3):
   a,b=[r['modal'][k] for r in samples if r['j']==j and r['l']==l]
   odd.append((b-a)*(d*d if k=='mean' else 1))
  print(k,odd,abs(odd[1]/odd[2]))
for l in range(3):
 v=[r for r in rows if r['off'] and r['l']==l and r['j']==4 and r['target']!=None]
 for k in ['angle','intensity']:
  print(l,k,'blank labels',Counter(r['b'] for r in v if dec(r['modal'][k],1e-12)==None))
