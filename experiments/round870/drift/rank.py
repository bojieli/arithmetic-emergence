from cancel import *
def response(dt,l,h,p=704):
 rows=[]
 for tag in ('early','middle','late'):
  ref,var=at(tag,dt)
  k=harm(ref,var,p,l,h)
  c=spectral(ref,var,p,l,h)[0][2]
  rows.append([k[1],k[2],c])
 return np.array(rows).T
R=response(.125,800,4320)
units=np.linalg.norm(R,axis=1)
print('units',units)
for dt in [.125,.0625]:
 for l,h in [(800,4320),(4320,8640),(800,8640)]:
  X=response(dt,l,h)
  w=np.linalg.svd(X/units[:,None],compute_uv=False)
  print(dt,l,h,'singular',np.round(w,5),'distance of carrier from breathing span',np.linalg.norm(X[2]-X[:2].T@np.linalg.lstsq(X[:2].T,X[2],rcond=None)[0])/np.linalg.norm(X[2]))
