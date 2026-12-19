from pathlib import Path
s=Path('mixedcheck.py').read_text()
s=s[:s.index('    if sign>0:\n        Jnorm')]+'''    op=op.tocsc()
    W=np.column_stack([phase.ravel(),2*F.ravel()])/np.sqrt(np.sum(phase**2)) if sign>0 else None
    def solve(Q):
        if W is None:return spsolve(Q,proj,permc_spec='NATURAL')
        Y=spsolve(Q,np.column_stack([proj,W]),permc_spec='NATURAL')
        return Y[:,:4]-Y[:,4:]@np.linalg.solve(W.T@Y[:,4:]+np.diag([0.,1.]),W.T@Y[:,:4])
    X=solve(op)
''' +s[s.index('    eff=np.linalg.inv'):]
s=s.replace("if __name__",'''    if sign<0 and np.linalg.det(eff)<0:
        kin=kron(eye(L),np.kron(D,np.eye(k)),format='csc')
        def objective(g):
            Y=solve(op+2*g*kin+g*g*eye(L*d,format='csc'))
            return np.linalg.det(np.linalg.inv(proj.T@Y)/fact)
        root=brentq(objective,0,.0001,xtol=1.e-10)
        print('odd instability',name,root,flush=True)
if __name__''')
Path('finish.py').write_text(s)
