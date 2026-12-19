from score import *
from scipy.optimize import minimize_scalar
q=dict(a=1.45258993,b=.90859257,c=1.67453551,d=1.62926401)
def dataset(dt,D):
    rows=[]
    for n in [496,502]:
        f=next(Path('../..').glob(f'round{n}/*/retarded.csv'))
        for r in csv.DictReader(f.open()):
            p=r['p']
            s=int(r['side'])
            if p[0]==p[1] and s:continue
            if [r[k] for k in ['j','kind','h','dt','width','D','start','T']]!=['0','pair','2',str(dt),'40',str(D),'450','1100']:continue
            fname=f.parent/'compact'/f'{p}_{D}_0_pair_2_{dt}_1100'
            x,v=[np.load(str(fname)+f'_{s}.npz')[k] for k in ['x','v']]
            y,u=[np.load(str(fname)+f'_{1-s}.npz')[k] for k in ['x','v']]
            rows.append((p[::-1] if s else p,x,v,y,(2*s-1)*u))
    data=get([496,502],D,dt)
    t=np.arange(1101)
    def predict(c):
        ans=[]
        for pair,x,v,y,u in rows:
            sep=abs(x-y)
            for _ in range(10):sep=abs(x-np.interp(t-sep/c,t,y))
            assert min((t-sep/c)[450:])>=0
            beta=np.interp(t-sep/c,t,u)/c
            S=q[pair[1]]/sep*np.sqrt((1+beta)/(1-beta))
            T=np.sqrt(1-(v/c)**2)
            X=np.array([-S*T,T-1])
            Y=np.cumsum(X,axis=1)-X/2
            for start,end in [(450,600),(700,900),(900,1100)]:
                g=(t>=start)&(t<=end)
                z=t[g]-t[g].mean()
                a,b=Y[:,g]@z/(z@z)*1e6
                G,K,M=data[pair,0,start]
                ans.append((a,b,M,G+K,'b' not in pair,start==900))
        return np.array(ans).T
    return predict
for dt in [.1,.05]:
    fit=dataset(dt,220)
    test=dataset(dt,260)
    A,B,y,C,ok,late=fit(1.)
    print('dt',dt,'N',len(A),'max reproduction discrepancy ppm',max(abs(A+B-C)))
    for label,idx in [('all',A!=0),('compact',ok>0),('late',late>0)]:
        def profile(c,both=False):
            a,b,z=fit(c)[:3,idx]
            g=a@(z-b)/(a@a)
            r=rms(z-g*a-b)
            return (g,r) if both else r
        c=minimize_scalar(profile,bounds=(.8,1.25),method='bounded',options={'xatol':1e-8}).x
        g,r=profile(c,True)
        aa,bb,yy,_,compact,late2=test(c)
        pick={'all':aa!=0,'compact':compact>0,'late':late2>0}[label]
        print(label,'g c',g,c,'train',r,'test',rms((yy-g*aa-bb)[pick]))
