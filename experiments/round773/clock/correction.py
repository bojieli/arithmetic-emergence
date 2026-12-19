from ledger import *
def traces(T,D,r,h='.04',law='tour',span=41):
    a,b,H,grad=records(T,law,h,D,r)
    t=np.arange(T+1)
    x0=a[:,:,3]-b[:,:,3]
    x=savgol_filter(x0,span,3,axis=0)
    dv=savgol_filter(x0,span,3,axis=0,deriv=1)
    x[:span//2]=0;dv[:span//2]=0
    G=b[:,:,7]-a[:,:,7]
    dg=a[:,:,9]-b[:,:,9]-grad*[-1,1]
    fix=-x*dg/2
    norm=(1+b[:,:,7])
    # Inverse age via dense monotone interpolation without integrating an assumed rate
    ages=np.column_stack([CubicSpline(b[:,i,6],t)(a[:,i,6]) for i in (0,1)])
    y=x*[1,-1];u=dv*[1,-1]
    ret=lambda s:np.stack([np.interp(t-D/c,t,p,left=0.)for p in s.T[::-1]],axis=1)
    src=(H/D+np.gradient(H,axis=0)/c)*ret(y)+H*ret(u)/c
    move=grad*y
    kin=.5*(u/c)**2
    integ=lambda y:cumulative_trapezoid(y,axis=0,initial=0)
    late=[(390,440)] if T==440 else [(480,720),(540,720),(600,720),(660,720)]
    for lo,hi in late:
        s=slice(lo,hi+1);z=t[s]-(lo+hi)/2
        slope=lambda q:z@q[s]/(z@z)
        expected={'probe':H,'central':G,'fractional':G/norm,'recenter':G+fix,'both':(G+fix)/norm,'move':move,'kin':kin,'src':src,'all':H+move+kin+src}
        values={k:-1e6*slope(integ(q)) for k,q in expected.items()}
        values['shift']=1e6*(slope(a[:,:,6])/slope(b[:,:,6])-1)
        values['age']=1e6*(slope(ages)-1)
        values['age_err']=values['age']-values['all']
        values['center_err']=values['both']-values['probe']-values['src']
        for i in (0,1):yield dict(T=T,D=D,r=r,h=h,law=law,span=span,lo=lo,hi=hi,k='MW'[i],**{k:y[i]for k,y in values.items()})
rows=[]
for T,law,h in [(440,'tour','.04'),(440,'uniform','.04'),(440,'tour','.08'),(720,'tour','.04'),(720,'tour','.08')]:
    for D in (200,240):
        for r in (28,36,42):
            for span in (25,41,61):
                rows.extend(traces(T,D,r,h,law,span))
with open('correction.csv','w') as file:
    w=csv.DictWriter(file,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
for row in rows:
    if row['r']==36 and row['span']==41 and row['h']=='.04' and row['law']=='tour':
        print(row['D'],row['k'],row['lo'],*[f'{k}={row[k]:.2f}' for k in list(row)[9:]])
