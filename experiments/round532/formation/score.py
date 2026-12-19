from pilot import *
import csv
models=['B','E50','all','rnd','first','same','virial']
def row(y,ch,b,T):
    u,a=fields(y,ch)
    t=y[:,0]
    E,F,R,_,B,*_=features(y,b)
    tr=np.flatnonzero((u>=b-2000)&(u<b))
    ts=np.flatnonzero((u>=b)&(u<b+T))
    anchor=tr[-1]
    assert np.allclose(fields(y[t<=b],ch)[0][-1],u[anchor])
    du=np.diff(u)
    period=np.median(du[tr[:-1]])
    amp=a[ts[:-1]].min()/np.median(a[tr[:-1]])
    jitter=np.max(np.abs(du[ts[:-1]]/period-1))
    covered=max(u[ts[0]]-b,b+T-u[ts[-1]])<1.2*period
    power=np.min(y[(t>=b)&(t<b+T),5])/18.242752486263
    gate=power>=.25 and amp>.2 and jitter<.2 and covered
    v=rate(u[ts])
    preds=[.41425058-.02527876*B,.41510955-.00092299*E,.40555250683,.40902569886,.40855425065,rate(u[tr]),.41562693777745*(1-.75*np.sqrt(3/np.pi)*B/(4*np.pi))]
    for model,w in zip(models,preds):
        err=w*(u[ts]-u[anchor])-2*np.pi*(ts-anchor)
        peak=np.abs(err).max()
        frac=abs(w/v-1)
        passed=int(gate and peak<1 and frac<.001)
        yield dict(ch=ch,b=b,T=T,n=len(ts),E50=E,E100=F,R=R,B=B,power=power,amp=amp,jitter=jitter,gate=int(gate),observed=v,model=model,pred=w,frac=frac,peak=peak,enderr=err[-1],passed=passed)
def getdata(root):
    d=[]
    for f in sorted(root.glob('*.npz')):
        y=np.load(f)['y']
        assert np.isfinite(y).all() and np.all(y[:,0]==np.arange(0,18001,2))
        for ch in [1,2]:
            for b,T in [(12000,2000),(16000,2000),(12000,6000)]:
                for r in row(y,ch,b,T):d.append(dict(name=f.stem,**r))
    return d
def evaluate(root=Path('data'),out='scores.csv'):
    d=getdata(root)
    with open(out,'w') as file:
        writer=csv.DictWriter(file,list(d[0]))
        writer.writeheader()
        writer.writerows(d)
    def med(r,k):return np.median([z[k] for z in r])
    for ch in [1,2]:
        for name in ('random','mix'):
            for b,T in [(12000,2000),(16000,2000),(12000,6000)]:
                subset=[r for r in d if r['ch']==ch and r['name'].startswith(name) and r['b']==b and r['T']==T]
                if not subset:continue
                for m in models:
                    r=[z for z in subset if z['model']==m]
                    print(name,ch,b,T,m,len(r),sum(z['gate'] for z in r),sum(z['passed'] for z in r),round(med(r,'frac')*1e6,1),round(med(r,'peak'),3))
if __name__=='__main__':evaluate()
