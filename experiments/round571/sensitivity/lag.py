from predict import *
import inspect
s=inspect.getsource(derive).replace('def derive','def sweep')
s=s[:s.index(' alpha=')]+"""
 q=(F*U)*F*(U+2*w*V)*W*h
 print(name,'full dQ per harmonic',q.sum(axis=(0,2)))
 for radius in (35,60,100,140,180,220,260,300,350,400,450,500):
  j=r<radius
  if not np.any(j):continue
  dQ=q[j].sum()
  print(name,radius,'dQ',dQ,'dQ1',q[j,1:3].sum(),'dQ2',q[j,3:5].sum(),'Q2',((F*U)**2*W*w*h)[j,3:5].sum(),'hyp',dGk[0]/(w*dQ),'kernel',dGk[0])
"""
exec(s)
for f in sorted(glob.glob('../../round494/moving/raw*_0.npz')):
 d=np.load(f);sweep('mixed' if d['w']<.4 else 'weak',d['r'],d['A'],float(d['w']))
