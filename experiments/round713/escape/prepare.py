import numpy as np
from pathlib import Path
for name in ('npair','nsel'):
    with open('../../round669/rotation/'+name+'_1e-05.bin','rb') as f:
        ids=np.fromfile(f,'i',3875).reshape(125,31)[:,:5]
        w=np.fromfile(f,'d',31)
        assert np.allclose(w[:5],[.5]+[-.125]*4) and not w[5:].any()
        x=np.fromfile(f,'d').reshape(2,125,801)
    M=np.zeros((125,125))
    M[np.arange(125)[:,None],ids]=w[:5]
    for on in (2400,3200):
        with open(f'{name}{on}.bin','wb') as g:
            ids.tofile(g)
            w[:5].tofile(g)
            np.pad(x,((0,0),(0,0),(0,on-400))).tofile(g)
            for z,m in [(1,.81765),(2,.415627),(1,.359436)]:
                F=np.repeat(np.eye(25),5,axis=0)*np.exp(2j*np.pi*z*np.arange(125)[:,None]/5)/np.sqrt(5)
                l,Q=np.linalg.eigh(F.conj().T@M@F)
                k=np.abs(np.sqrt(np.abs(l))-m)<1e-5
                assert k.sum()==5
                U=F@Q[:,k]
                assert np.linalg.norm(M@U-U*l[k])<1.e-12
                np.array([np.sqrt(l[k][0])]).tofile(g)
                U.conj().T.tofile(g)
