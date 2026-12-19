from ledger import *
def run_passive(T,D,r,h,law,kind):
    a,b,H,grad=records(T,law,h,D,r,kind)
    t=np.arange(T+1)
    walk=t[:,None]
    S=H/D+np.gradient(H,axis=0)/c
    ages=np.column_stack([CubicSpline(b[:,i,6],t)(a[:,i,6]) for i in (0,1)])
    integ=lambda y:cumulative_trapezoid(y,axis=0,initial=0)
    ret=lambda s:np.stack([np.interp(t-D/c,t,p,left=0.)for p in s.T[::-1]],axis=1)
    late=[(390,440)] if T==440 else [(480,720),(540,720),(600,720),(660,720)]
    for name,G in [('measured',grad),('spherical',S)]:
        v=c*c*integ(G)
        x=integ(v)
        motion=G*x
        src=H*ret(v)/c+S*ret(x)
        kin=.5*(v/c)**2
        C=H+motion+src+kin
        calc=walk-integ(C)
        prediction=np.column_stack([CubicSpline(t,b[:,i,6])(calc[:,i]) for i in (0,1)])
        for lo,hi in late:
            s=slice(lo,hi+1);z=t[s]-(lo+hi)/2
            slope=lambda q:z@q[s]/(z@z)
            vals={k:-1e6*slope(integ(y)) for k,y in dict(probe=H,move=motion,src=src,kin=kin,total=C).items()}
            vals.update(age=1e6*(slope(ages)-1),raw=1e6*(slope(a[:,:,6])/slope(b[:,:,6])-1),pred=1e6*(slope(prediction)/slope(b[:,:,6])-1))
            vals.update(age_err=vals['age']-vals['total'],raw_err=vals['raw']-vals['pred'],delay=(ages-calc)[hi])
            for i in (0,1):yield dict(T=T,D=D,r=r,h=h,law=law,kind=kind,name=name,lo=lo,hi=hi,k=kind[i],side=i,**{k:y[i] for k,y in vals.items()})
rows=[]
for T,law,h in [(440,'tour','.04'),(440,'uniform','.04'),(440,'tour','.08'),(720,'tour','.04'),(720,'tour','.08')]:
    for D in (200,240):
        for r in (28,36,42):
            for kind in (['MW','WW'] if law=='tour' and T==440 else ['MW']):
                rows.extend(run_passive(T,D,r,h,law,kind))
with open('passive.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
for row in rows:
    if row['r']==36 and row['h']=='.04' and row['law']=='tour' and row['name']=='measured':
        print(row['D'],row['kind'],row['k'],row['lo'],*[f'{k}={row[k]:.5f}' for k in list(row)[11:]])
