from all import *
w=second(0)
i=np.where(w==0)[0][::4]
p=np.array([pop(j) for j in range(len(i))])
def variants(pair):
 inds=np.array([i[j] for j in range(2,len(i)) if [p[j-2],p[j-1]]==pair])
 paths={}
 for j,a in enumerate(inds[1:]):
    x=w[inds[j]:a];paths[x.tobytes()]=x
 m=next(i for i in range(1,2001) if np.ptp(w[inds[1:]-i]))-1
 n=next(i for i in range(1,2001) if np.ptp(w[inds[:-1]+i]))-1
 return list(paths.values()),m,n
