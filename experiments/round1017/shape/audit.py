from fit import *
training=trainset()
g,q,X,Y=training
for name in ['all','all6']:
    A=matrix(X,q,name,False).reshape(-1,15 if name=='all' else 21)
    rmsX=(A**2).mean(0)**.5
    fit0=fit(A.reshape(len(X),2,-1),Y,.001)
    H=A/rmsX
    reg=np.linalg.inv(H.T@H+len(H)*.001*np.eye(H.shape[1]))
    lev=np.einsum('ij,jk,ik->i',H,reg,H)
    print(name,'in-sample leverage range',min(lev),max(lev),'singular values',np.linalg.svd(H,compute_uv=False))
    for hold in ['loaded','stripped']:
        for z in 'lp':
            r=np.load(f'../../round1008/joint/{hold}_{z}_0.0625.npz')
            y,x=record(r['0.0'],r['1.0'],r['-1.0'])
            a,t=agg(y,x)
            print(hold,z,'even/odd feature visibility',np.round(projection(x,t.mean()),5))
            row=matrix(a[None],np.array([0]),name,False)[0].mean(0)
            h=row/rmsX
            print('leverage',h@reg@h,'max abs/ envelope',max(abs(row)/np.max(abs(A),0)),'prediction',row@fit0,'absolute sum',sum(abs(row*fit0)))
            print('contributions',np.round(row*fit0,2))
            print('remove group influence',np.round([row@fit(matrix(X[g!=k],q[g!=k],name,False),Y[g!=k],.001) for k in range(4)],2))
