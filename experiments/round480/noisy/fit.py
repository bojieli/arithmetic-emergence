from observe import *
def norm(A):return np.sqrt(np.mean(A*A))
def bundle(name,r):
    a=np.load(name+str(r)+'.npz')
    return a['ref'],a['actual'],a['J']
def data(label,T,rate=32,actualrate=None):
    L=range(4) if label=='one' else range(4,8)
    A,b,J=bundle('train',rate)
    if actualrate:b=bundle('train',actualrate)[1]
    return L,A[L,:2*T].ravel(),b[L,:2*T].ravel(),J[L,:2*T].reshape(-1,31)
def ridge(J,sigma):
    u,s,v=np.linalg.svd(J,full_matrices=False)
    return (v.T*(s/(s*s+31*(sigma/.01)**2)))@u.T
if __name__=='__main__':
    ref,f,W=bundle('waves',32)
    W=W.reshape(2,-1,31)
    norms=[norm(a) for a in (f-ref)]
    print('wave norms',norms)
    errs=[]
    for label in ['one','two']:
        for T in [8,16]:
            L,A,b,J=data(label,T)
            U,s,V=np.linalg.svd(J,full_matrices=False)
            print(label,T,'s',s[0],s[-1],'cond',s[0]/s[-1],'linear ratio',norm(b-A-J@truth)/norm(b-A))
            print('largest weak wave rms',*[.01*norm(w@V[-1]) for w in W])
            for sigma in [1e-7,1e-5]:
                z=rng.normal(size=(31,128))*sigma
                for method,reg in [('ols',0),('ridge',31*(sigma/.01)**2)]:
                    op=V.T*(s/(s*s+reg))
                    for model,resid in [('lin',s*(V@truth)),('real',U.T@(b-A))]:
                        beta=op@(resid[:,None]+z)
                        diff=beta-truth[:,None]
                        vals=[norm(w@diff)/norm(w@truth) for w in W]
                        print(sigma,method,model,'SNR',sum(s*.01>sigma),'relL2',norm(diff)*31**.5/.01,'wave',*vals)
                        errs.append([label,T,sigma,method,model,norm(diff)*31**.5/.01,*vals])
        for r,ra in [(16,16),(16,32),(32,32)]:
            L,A,b,J=data(label,16,r,ra)
            B=ridge(J,1e-7)@(b-A)
            print('dt',r,ra,'relL2',np.linalg.norm(B-truth)/.01)
    np.savetxt('errs.csv',np.array(errs),delimiter=',',fmt='%s',header='source,T,sigma,method,data,relL2,wave1,wave2')
