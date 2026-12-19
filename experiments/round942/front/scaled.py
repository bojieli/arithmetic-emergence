from sample import *
for tab in [tour,pal()]:
 # exact curvature low-k neutral from corrector, PCG
 from scipy.sparse.linalg import cg
 n=tab.shape[0]
 m=n*N
 a=tab
 df=a-np.roll(a,1,axis=0)
 exact=(1/(1/a).mean(0))
 rhs=df.ravel()
 def lap(x):
    v=x.reshape(a.shape)
    w=a*(np.roll(v,-1,axis=0)-v)
    return (np.roll(w,1,axis=0)-w+h*h*(4*v-sum(v[:,i] for i in ids[:,1:].T))/8).ravel()
 def inv(x):
    v=x.reshape(a.shape)
    f=np.cumsum(v-v.mean(0),axis=0)
    c=(f/a).sum(0)*exact/n
    f=np.cumsum((c-f)/a,axis=0)
    w=v.mean(0)@U
    w[1:]/=(mass[1:]*h*h)
    w[0]=0
    return (np.roll(f-f.mean(0),1,axis=0)+w@U.T).ravel()
 print('n,min,meanSquareRoot,max',n,np.sqrt(exact.min()),np.sqrt(exact.mean()),np.sqrt(exact.max()))
 for p in [2.5,1.25,.625,.3125,.15625,.078125]:
    h=p/n
    x,info=cg(LinearOperator((m,m),lap),rhs,M=LinearOperator((m,m),inv),rtol=1e-11)
    print('P,acoustic,excess,relative residual',p,np.sqrt(a.mean()-rhs@x/m),np.sqrt(a.mean()-rhs@x/m)-np.sqrt(exact.mean()),np.linalg.norm(rhs-lap(x))/np.linalg.norm(rhs))
