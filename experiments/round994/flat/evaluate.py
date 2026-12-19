from train994 import *
from scipy.integrate import cumulative_trapezoid
from pathlib import Path
base=Path('../../round982/stretch')
def panels(q):
    u=V.tags[q]
    r=Path('../../round989/adversarial')
    ref=np.load(base/f'states_3_{u}_1.0_0.04.npz')['0.0']
    for name,i in zip(('cancel','delay','extreme'),range(3)):
        z=np.load(r/f'states_{i}_{u}_1.0_0.04.npz')
        yield 'R989',name,ref,z['1.0'],z['-1.0'],[(2096,2176),(1810,1890),(1920,2000)]
    p=Path('../../round981/isotropic')
    for s in (1,2,3):
        r=base/f'states_{s}_{u}_0.5_0.04.npz' if s>1 else p/f'states_{u}_0.5_0.04.npz'
        z=np.load(r);n=len(z['1.0'])
        yield 'R982',str(s),z['0.0'],z['1.0'],z['-1.0'],[(n-89,n-9),(n-329,n-249)]
    path=Path('../../round938/triple')
    a,b=[np.load(path/f'{key}_{q}200_.04_1080_2.npy')[:,0]for key in ['pair','inverse']]
    yield 'R938','triple',iso(q),a,b,[(992,1072),(740,900),(900,1072)]
def readings(q,c,a,z,params,check=False):
    p=phase(z,'project')
    cal={q:(phase(a,'project'),np.column_stack([c,V.features(a)[:,1:]]))}
    ref=interp(*cal[q],p);x=ref[:,0]
    delta=V.features(z)[:,1:]-ref[:,1:]
    g=delta@params.T
    assert np.min(1+g)>0
    y=cumulative_trapezoid(1/(1+g),x,axis=0,initial=0)+x[0]
    if check:
        old=emit(z,q,cal,coeff)
        assert np.max(abs(old-y[:,:2]))<1e-9
    return y,np.max(abs(g),axis=0)
def evaluate(q,params):
    results=[]
    for (family,tag,a,x,y,windows),w in zip(panels(q),panels('l')):
        t=np.arange(len(a));c=coord(w[2])
        r=readings(q,c,a,a,params,True)[0]
        z=[];amp=[]
        for s in [x,y]:
            f,g=readings(q,c,a,s,params,True)
            z.append(np.stack([CubicSpline(b,t)(h)for b,h in zip(r.T,f.T)],1)-t[:,None]);amp.append(g)
        zp,zm=z
        odd=(zp-zm)*5e5;even=(zp+zm)*5e5
        for j,(lo,hi) in enumerate(windows):
            ix=t[lo:hi+1]
            results.append((family,tag,q,j,lo,hi,odd[ix].mean(0),even[ix].mean(0),np.polyfit(ix,odd[ix],1)[0],np.max(amp,0)))
    return results
def summary(rows,subset):
    data=np.stack([np.array(r[6:])for r in rows if subset(*r[:6])])
    rms=lambda x:np.mean(x*x,0)**.5
    o,e,s=rms(data[:,:3]);signed=np.sqrt(o*o+e*e)
    print('n',len(data),'rows odd, even, signed, slope, maximum |g|',np.array([o,e,signed,s,data[:,3].max(0)]).round(5))
def main():
    pars=np.load('parameters.npz');r=[]
    for q in 'lmp':r+=evaluate(q,pars[q])
    print('columns',methods)
    import csv
    with open('scores.csv','w') as f:
        w=csv.writer(f)
        w.writerow(['family','tag','q','window','lo','hi','method','odd','even','odd_slope','max_g'])
        for row in r:
            for key,*v in zip(methods,*row[6:]):w.writerow([*row[:6],key,*v])
    for family in ['R989','R982','R938']:
        for j in range(2 if family=='R982' else 3):
            print(family,j);summary(r,lambda a,b,c,d,*_:a==family and d==j)
    print('earlier windows all')
    summary(r,lambda a,b,c,d,l,h:h<2176)
    for q in 'lmp':
        print('earlier',q)
        summary(r,lambda a,b,c,d,l,h:h<2176 and c==q)
    for row in r:
        if not row[3]:print(*row[:3],'odd',row[6].round(2),'even',row[7].round(2))
if __name__=='__main__':main()
