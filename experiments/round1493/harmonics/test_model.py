from model import *
rng=np.random.default_rng(1493)
coef=rng.normal(size=(8,200))*.001
def series(a,n):
 z=np.tile(coef[0],(len(a),1))
 for j in range(1,n+1):
  z+=np.cos(j*a)[:,None]*coef[2*j-1]
  if j!=4:z+=np.sin(j*a)[:,None]*coef[2*j]
 return z
pred=forecast(series(angles,4))
for j in range(1,4):assert peak(pred[j-1]-series(targets,j))<1e-14
r=metrics(pred[2],series(targets,4))
assert r['correct']==4 and r['odd']<1e-10
assert metrics(pred[0],pred[2])['odd']>.1
assert metrics(pred[0],pred[2]*0)['odd'] is None
print('Three orders, fourth cosine, classifications, odd and zero cases passed')
