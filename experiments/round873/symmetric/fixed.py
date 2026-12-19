from score import *
def at_site(folder,tag,q,n):
 x=np.load(Path(folder)/f'{tag}_{q}200_.04_{n}_2.npy').reshape(n+1,2,25,5)
 a=x@np.exp(4j*np.pi*np.arange(5)/5)/5
 p=np.angle((a[1:]*a[:-1].conj()).sum(-1))
 return np.vstack([np.zeros(2),p]).cumsum(0)
def gap(tag):
 out=[]
 for q in 'lm':
  a=at_site('.',tag,q,720)
  b=at_site('../../round862/reference','isolated',q,724)
  assert abs(a[:,1]-read(tag,q)[:,1,6]).max()<1e-8
  y=CubicSpline(b[:,0],np.arange(725),extrapolate=False)(a[:,0])
  z=CubicSpline(b[:,1],np.arange(725),extrapolate=False)(a[:,1])
  assert np.isfinite(y+z).all()
  print(tag,q,'max age difference fixed vs R36',abs(y-z).max())
  out.append((y-t)*1e6)
 return out[1]-out[0]
a,b=map(gap,['pair','inverse'])
for i in [540,600]:print(i,'pair inverse odd even ppm',slope(np.array([a,b,(a-b)/2,(a+b)/2]),i))
