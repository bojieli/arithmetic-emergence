from pathlib import Path
exec(Path('../../round1008/joint/design.py').read_text().split("if __name__")[0])
E=.0031655
r=np.arange(2817)
basis,primitive=pulse(np.eye(len(cen)),r)
def solve(label,equalities):
    A=equalities/np.linalg.norm(equalities,axis=1)[:,None]
    _,s,Q=np.linalg.svd(A,full_matrices=False)
    assert s[-1]>1.e-9
    objective=g[0]-g[1]
    gap=objective-Q.T@(Q@objective)
    b=bernstein()
    for inner in [False,True]:
        M=b.reshape(-1,len(cen)) if inner else np.vstack([b[:,0],b[-1,-1]])
        res=linprog(-gap/np.linalg.norm(gap),A_ub=csr_matrix(np.vstack([M,-M])),b_ub=np.ones(2*len(M)),A_eq=Q,b_eq=np.zeros(len(Q)),bounds=(None,None),method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        assert res.success
        v=res.x/norm
        print(label,'inner',inner,'LP',objective@v,'peak',peak(v),'eq',np.max(abs(Q@v)))
    v-=Q.T@(Q@v)
    v/=peak(v)
    y,H=pulse(v,r)
    print(label,'forecast',g@v,'gap',objective@v,'peak',peak(v),'sum',v.sum(),'old feature nulls',abs(old@v).max())
    assert abs(v.sum())<1.e-8 and abs(H[1811:]).max()<1.e-8
    H[1811:]=0
    np.savez(label+'.npz',v=v,b=y,h=H,pred=g@v)
g=[]
for q in 'lp':
    h,b=np.load(q+'.npy')
    g.append((h@primitive+b@basis)*1.e6*E)
g=np.array(g)
old=np.array([model(q,loaded)[1:] for q in 'lmp' for loaded in (False,True)]).reshape(-1,len(cen))*E*1.e6
old-=old.mean(1,keepdims=True)
print('previous R1008',g@np.load('../../round1008/joint/drive.npz')['v'])
print('basis',len(cen))
solve('free',np.ones((1,len(cen))))
solve('null',np.vstack([np.ones(len(cen)),old]))
