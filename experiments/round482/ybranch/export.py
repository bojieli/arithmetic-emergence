from pathlib import Path
s=Path('finish.py').read_text()
s=s[:s.index("        print('odd instability'")]+'''
        print('odd instability',name,root,flush=True)
        A=op+2*root*kin+root**2*eye(L*d,format='csc')
        Y=solve(A)
        V=np.linalg.inv(proj.T@Y)
        eig=Y@V@np.linalg.svd(V)[-1][-1]
        print('relative residual',np.linalg.norm(A@eig)/np.linalg.norm(eig))
        fields=eig.reshape(L,2*n+1,k)@C.T/r[:,None,None]
        fields[:,1:]/=np.sqrt(2)
        da=mixed.unpack(fields)
        rr=np.arange(4002)*.25
        Q=np.zeros((len(rr),25,5));P=Q.copy()
        for j in range(n+1):
            v=mixed.CubicSpline(np.r_[-r[0],r],np.concatenate([da[j][:1],da[j]]))(rr.clip(max=r[-1]))
            v*=np.cos(.5*np.pi*np.clip((rr-200)/80,0,1))[:,None]**2
            v=v[:,:,None]*np.exp(4j*np.pi*j*np.arange(5)/5)
            Q+=(2 if j else 1)*v.real;P+=2*j*w*v.imag
        P+=root*Q
        norm=np.max(np.sqrt(Q**2+(P/w)**2))
        print('normalization',norm)
        np.savez_compressed('unstable.npz',dX=(Q/norm).reshape(-1,5,5,5),dP=(P/norm).reshape(-1,5,5,5),r=rr,w=w,gamma=root)
setup('../r486/rawm0.394591845_0.5_500.0_4_0.npz',-1)
'''
Path('vector.py').write_text(s)
