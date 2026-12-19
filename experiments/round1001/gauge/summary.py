from inspectwalk import *
def stats(n,tag,dr):
 z=np.load(f'{n}_{tag}_{dr}.npz')['x']
 E=z[:,:4].sum(1)
 return np.c_[1e6*(E/E[0]-1),100*np.sqrt(z[:,7]/z[0,6]),100*np.sqrt(z[:,8]/z[0,6]),np.sqrt(z[:,15]/z[:,11]),abs(z[:,18:]).max(1),100*np.sqrt(z[:,4]/z[:,5]),100*np.sqrt(z[:,13]/z[:,6])]
labels=['reference','bare','pin','weighted','R96','R36','R48','R24','box']
x=[]
print('word profile mode dEppm Odd% mismatch% rigidRMS rigidMax flux% neutral%')
for n in cfg:
 for tag in ['pure','mixed','weak']:
  a=stats(n,tag,2);x.append(a)
  for k in [8,4,2,3]:print(n,tag,labels[k],*['%.7g'%y for y in a[k]])
  if tag=='pure':print(n,'max spatial change',abs(a-stats(n,tag,1)).max(0))
x=np.array(x)
for k in [4,2,3]:
 print(labels[k],'max abs difference from global',abs(x[:,k]-x[:,8]).max(0))
 print(labels[k],'odd ratio, energy diff',x[:,k,1]/x[:,8,1],x[:,k,0]-x[:,8,0])
 assert np.all(x[:,3,1]<x[:,8,1])
 assert np.all(x[:,3,2]<x[:,8,2])
 assert np.all(x[:,3,5]>x[:,8,5])
