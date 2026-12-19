from run import *
srcscore=Path('../../round1254/echo/score.py').read_text()
exec(srcscore[:srcscore.index('def analyze():')])
def inspect(h,lag,s,T):
 a=raw(h,lag,s,T)
 for method in ('positive','raw'):
    for m,mass in zip('ab',[.4156269377774534,.3594356706798569]):
        f=lambda p:a[p+m+'r']-1j*a[p+m+'i']
        z=f('')
        if method=='positive':z=.5*(z+1j*f('d')/mass)
        p=-np.unwrap(np.angle(z/z[0]));p[0]=0
        d=np.diff(p);amp=abs(z/z[0])
        bad=np.flatnonzero((d<=0)|(d>=np.pi)|(amp[1:]<=.05))
        yield dict(h=h,lag=lag,s=s,T=T,method=method,m=m,first=a['t'][bad[0]+1] if len(bad) else np.inf,amp=min(amp),minstep=min(d),maxstep=max(d))
def check():
 checks=[];ph=[]
 for key in jobs():
    if not path(*key).exists():continue
    h,lag,s,T=key
    a=raw(*key)
    ph.extend(inspect(*key))
    old=0.
    if not lag:
        name=0 if not s else .02*s
        prev=np.genfromtxt(f'../../round1251/stationary/data/{h}_4_native_{name}.csv',delimiter=',',names=True)
        old=max(max(abs(prev[k]-a[k][:len(prev)])) for k in ['ar','ai','br','bi','dar','dai','dbr','dbi','inner','non','mean'])
    checks.append(dict(h=h,lag=lag,s=s,T=T,launch=min(a['inner']/a['non'][0]),current=min(a['inner']/a['non']),drift=max(abs(a['total']/a['total'][0]-1)),old=old))
 save('checks',checks);save('phase',ph)
 for v in ph:
    if np.isfinite(v['first']):print(v)
 print(len(checks),min(r['amp'] for r in ph),min(r['minstep'] for r in ph),max(r['maxstep'] for r in ph),min(min(r['launch'],r['current']) for r in checks),max(r['drift'] for r in checks),max(r['old'] for r in checks))
 return ph
def analyze(ph):
 rows=[]
 for h in (1,.5):
    for lag in (0,360,720):
        for method in ('positive','raw'):
            if any(r['h']==h and r['method']==method and (r['s']==0 or r['lag']==lag) and np.isfinite(r['first']) for r in ph):continue
            t,T,y=residual(h,lag,1,method)
            _,T0,z=residual(h,lag,-1,method)
            for sign,u,p in [('pos',T,y),('neg',T0,z),('odd',t,(y-z)/2),('even',t,(y+z)/2)]:
                for start in [1200,0]:
                    idx=t>=start
                    for i,a in enumerate(p):
                        w=score(t[idx],u[idx],a[idx])
                        rows.append(dict(h=h,lag=lag,method=method,sign=sign,start=start,mode=i,**w))
 save('scores',rows)
if __name__=='__main__':
 ph=check()
 if len(ph)==56:analyze(ph)
