from pathlib import Path
src=Path('finish.py').read_text()
src=src[:src.index('    if sign<0 and np.linalg.det')]
src=src.replace('z[:,mixed.lookup]','z').replace('C=np.eye(25)[:,mixed.sub]','C=np.eye(25)').replace('    C=C+sign*C[mixed.inv]','').replace('mixed.sub if sign==1 else mixed.sub[1:]','np.arange(25)').replace('P=np.eye(5)[:,:3];P=P+sign*P[(-np.arange(5))%5]','P=np.eye(5)').replace('k,4))','k,8))').replace('L*d,4)','L*d,8)').replace('Y[:,:4]','Y[:,:8]').replace('Y[:,4:]','Y[:,8:]').replace('np.eye(2)','np.eye(4)')
src=src.replace("Y=spsolve(Q,np.column_stack([proj,W]),permc_spec='NATURAL')","""loc=round(5/h)
        pin=np.column_stack([proj,W]).reshape(L,d,-1)[loc].copy()
        pin=pin/np.linalg.norm(pin,axis=0)
        S=pin@pin.T
        aux=np.zeros_like(proj)
        aux=np.zeros((L,d,10))
        aux[loc]=pin
        Y=np.column_stack([proj,W,aux.reshape(L*d,10)]).reshape(L,d,-1)
        main=H.reshape(L,d,d)+np.kron(D@D,np.eye(k))+2*np.eye(d)/h**2
        main[loc]+=S
        main[0]+=np.eye(d)/h**2
        for l in range(L):
            if l:
                main[l]-=main[l-1]/h**4
                Y[l]+=Y[l-1]/h**2
            main[l]=np.linalg.inv(main[l])
            Y[l]=main[l]@Y[l]
        for l in range(L-2,-1,-1):
            Y[l]+=main[l]@Y[l+1]/h**2
        Y=Y.reshape(L*d,-1)
        B=np.column_stack([proj,W,aux.reshape(L*d,10)])
        R=Q@Y-B
        R[loc*d:(loc+1)*d]+=S@Y[loc*d:(loc+1)*d]
        print('check',np.linalg.norm(R))
        T=B.T@Y
        T[9,9]+=1
        T[10:,10:]-=np.eye(10)
        return Y[:,:8]-Y[:,8:]@np.linalg.solve(T[8:,8:],T[8:,:8])""")
exec(src)
for f in sorted(glob.glob(sys.argv[1])):setup(f,1)
