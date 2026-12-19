from pilot import *
import csv
def estimate(y,b):
    s=y[(y[:,0]>=b-2000)&(y[:,0]<b)]
    u,f,v,g,s10,s30,s50=s[:,10:].T
    def w(n,d):return 10*np.arcsin(.1*np.sqrt(-np.sum(n)/np.sum(d)))
    def joint(idx):return w((u*f+v*g)[idx],(u*u+v*v)[idx])
    return dict(force=w(u*f,u*u),joint=joint(slice(None)),sparse=joint(slice(0,None,47)),first50=joint(slice(-25,None)),central=s10.mean(),inner=s30.mean(),outer=s50.mean())
def derive(folder='train'):
    d=[]
    for f in sorted(Path(folder).glob('*.npz')):
        y=np.load(f)['y']
        if folder=='train':
            assert np.max(np.abs(y[:,:10]-np.load(Path('data')/f.name)['y']))<1.e-8
        for b in [12000,16000]:
            q=estimate(y,b)
            for ch in [1,2]:
                u,a=fields(y,ch)
                v=rate(u[(u>=b)&(u<b+2000)])
                d.append(dict(tag=f.stem,ch=ch,b=b,observed=v,**q))
    return d
if __name__=='__main__':
    d=derive()
    for ch in [1,2]:
        s=[r for r in d if r['ch']==ch]
        w=np.array([x['observed'] for x in s])
        for x in s:print(x['tag'],ch,x['b'],*['%.7g'%x[k] for k in list(x)[3:]])
        for k in list(s[0])[4:]:
            a=np.array([x[k] for x in s])
            p=np.polyfit(a,w,1)
            print(ch,k,'fit',p,'raw median',np.median(abs(a-w)),'fit median',np.median(abs(np.polyval(p,a)-w)))
