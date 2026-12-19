from score import *
for k in ('aa','bb'):
 def obs(kind):return read((k,0,0,kind,2,.1,1100))[1]
 x=obs('rest');y=obs('mirror').conj()
 print(k,'reflected isolated vs rest, max W discrepancy',abs(x-y).max(),'relative L2',np.linalg.norm(x-y)/np.linalg.norm(x))
