from search import *
v=[]
for k in ('plain','guard','ratio'):
 c=np.loadtxt(k+'.txt');r=evaluation(c)
 print(k, r, 'peak',r[:,3].max(), 'ratios', r[:,3]/evaluation(x0)[:,3],flush=True)
 if np.all(r[:,3]<.95*evaluation(x0)[:,3]):v.append((r[:,3].max(),k,c))
best,k,c=min(v)
print('selected',k,best)
np.savetxt('selected.txt',c)
