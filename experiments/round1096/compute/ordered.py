from model import *
for j in [55,67]:
    Q=rotate(j,1096,True)
    K=Q@M@Q.T
    e,u=np.linalg.eigh(K)
    p=u[:,1:11]@u[:,1:11].T
    t=u[:,11:25]@u[:,11:25].T
    print(j,'T112',125*np.sum(p*p*t),'orthogonality',np.linalg.norm(Q.T@Q-np.eye(125)),'vacuum',np.linalg.norm(Q.sum(1)-1),'launch',np.linalg.norm(Q@v-v),'commutators',*[np.linalg.norm(Q*k[None,:]-Q*k[:,None])for k in media[j-48]],'distance',np.linalg.norm(K-M),'nonlinear',np.linalg.norm(Q@(v*v)-v*v))
