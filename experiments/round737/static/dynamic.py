from score import *
def fit(R,D,c,nmin,p):
 ix=(D[:,2]==c)&(D[:,0]>=nmin)
 w=D[ix,0]**1.5
 X=np.column_stack((np.ones(len(w)),(D[ix,0]/32)**-p))
 mat=np.linalg.pinv(X*w[:,None])*w
 out=mat@R[ix]
 e=R[ix]-X@out
 base=out[0]**.5
 diff=e*mat[0,:,None]/(2*base)
 d=np.c_[diff,diff[:,1:2]-diff[:,2:3],(diff[:,1:2]+diff[:,2:3])/2]
 a,y,z=base
 print(c,nmin,p,'static speeds, X−Y, XY',fmt([a,y,z,y-z,np.hypot(y,z)/np.sqrt(2)]),'se',fmt(np.sqrt((d*d).sum(axis=0))))
 return out
def summary(name):
 D=np.loadtxt(name)
 R=adjusted(D,np.ones(len(D),bool))
 for m in [24,32,48]:
    for c,p in [(0,1),(1,3)]:
       out=fit(R,D,c,m,p)
 return fit(R,D,1,24,3)[0]
def dynamics(base):
 z=np.loadtxt('../../round733/bands/results.log',max_rows=36)
 out=[]
 for n in [64,128,192]:
    data=np.array([z[(z[:,0]==s)&(z[:,1]==n),5].reshape(2,2) for s in np.unique(z[:,0])])
    av=data.mean(axis=1)
    ref=np.array([base[1],(base[1]+base[2])/2])**.5
    print('R733',n,'means',fmt(av.mean(axis=0)),'se',fmt(av.std(axis=0,ddof=1)/np.sqrt(len(av))),'resid',fmt(av.mean(axis=0)-ref))
    out.append(av)
 for p in [1,2]:
    M=np.array([64.,128.,192.])
    H=np.column_stack((np.ones(3),(64/M)**p));proj=np.linalg.pinv(H)[0]
    est=proj@np.mean(out,axis=1)
    print('dynamic intercept',p,fmt(est),'se',fmt(np.sqrt((proj**2)@np.var(out,axis=1,ddof=1)/3)))
if __name__=='__main__':
 for name in ['first.txt','panel.txt']:
    print(name)
    base=summary(name)
    dynamics(base)
