from explore665 import *
from bank import calculate,orientation
from expanded import qorbit,U
Z=X.copy()
Y=np.array([endpoints(prev/(r['case']+'_1e-05_.05.txt')) for r in p])
rng=np.random.default_rng(6781)
perms=np.argsort(rng.random((100000,len(X))),axis=1)
for rep in ['drive','response']:
    for orbit in [25,50]:
        Z=X.copy()
        for i,r in enumerate(p):
            c=orientation(int(r['case'][-5:]))
            if rep=='response':Z[i,2]=-calculate(c)[-1]
            if orbit==50:Z[i,1]=max(Z[i,1],max(abs(qorbit().conj()@U@c)**2)/12.5**2)
        for j in [0,1]:
            y=Y[:,j]
            a,b,P=partial(rankdata(Z,axis=0),rankdata(y),0,[1,2])
            rho=corr(a,b)
            null=b[perms]@P
            r=null@a/(np.linalg.norm(a)*np.linalg.norm(null,axis=1))
            errors=[loo(Z,y,cols,'raw')[0]-y for cols in [[1,2],[0,1,2]]]
            rmse=[np.mean(e*e)**.5 for e in errors]
            wins=sum(abs(errors[1])<abs(errors[0]))
            print(rep,orbit,['retention','absolute'][j],rho,(1+np.count_nonzero(abs(r)>=abs(rho)-1.e-12))/100001,*rmse,wins)
