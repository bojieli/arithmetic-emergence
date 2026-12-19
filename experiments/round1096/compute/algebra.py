from model import *
for j in [55,67]:
    b=media[j-48];h=1/np.mean(1/b,axis=0)
    sp=np.linalg.eigvalsh(M)
    for key in keys:
        K,w=law(j,key)
        assert np.max(abs(sp-np.linalg.eigvalsh(K)))<1e-12 and np.max(abs(K.sum(1)))<1e-12
        e,u=np.linalg.eigh(K)
        p=u[:,1:11]@u[:,1:11].T
        t=u[:,11:25]@u[:,11:25].T
        T=125*np.sum(p*p*t)
        print(j,key,'T112',T,'launch overlap',np.linalg.norm(p@w)**2/125,'nonzero offdiagonal',np.sum(abs(K[0,1:])>1e-10),'max positive offdiag',max(K[0,1:]))
        if key.isdigit():
            q=rotate(j,int(key))
            first=max(np.linalg.norm(q@v-v),np.linalg.norm(q.sum(1)-1),np.linalg.norm(q.T@q-np.eye(125)))
            err=np.linalg.norm(q*h[None,:]-q*h[:,None])
            miss=max(np.linalg.norm(q*k[None,:]-q*k[:,None])for k in b)
            print('orthogonal constraints',first,'effective commute',err,'microscopic commute',miss,'matrix distance',np.linalg.norm(K-M),'squared input mismatch',np.linalg.norm(q@(v*v)-v*v))
            assert max(first,err)<1e-9
