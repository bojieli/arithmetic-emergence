import sys
sys.path.insert(0,'../../round890/count')
from trend import *
from scipy.interpolate import CubicSpline
base=dict(replay='883/replay',uniform='791/uniform',return_='875/return',inverse='875/return',isolated='862/reference')
t=np.arange(721)
arrival=np.arange(281)+200/.712768189823743
def file(r,q):
    return f'../../round{base[r]}/{r.strip("_")}_{q}200_.04_{724 if r=="isolated" else 720}_2'
@lru_cache(None)
def phase(r,q,method):
    f=file(r,q)
    if method=='txt':return np.loadtxt(f+'.txt').reshape(-1,2,3,10)[:,0,1,6]
    x=np.load(f+'.npy')[:,0]
    return detector(x,method)
def label(r,q):
    if r=='uniform':return [(r,q),(r,'ww' if q=='l' else 'mw')]
    return [('isolated',q),(r,q)]
def streams(r,method):
    return np.array([phase(s,q,method)[:721]for body in 'lm' for s,q in label(r,body)])
def reference(r):
    def age(q):
        iso,ex=label(r,q)
        if r=='replay':iso=('uniform',q)
        p=phase(*iso,'txt')
        return CubicSpline(p,np.arange(len(p)),extrapolate=False)(phase(*ex,'txt'))
    gap=1e6*(age('m')-age('l'))
    assert np.isfinite(gap).all()
    return gap
def rate(y,a,b):
    return np.polyfit(t[a:b+1],y[a:b+1],1)[0]
def arrival_age(g):
    h=CubicSpline(t[:len(g)],g)(arrival)
    return h-h[0]
def early(x):
    return [rate(x,a,b)for a,b in [(0,100),(100,200),(200,280)]]
def rms(x):return np.mean(x*x)**.5
def compare_rows(tag,obs,ref,n):
    end=720+min(n,0)
    offset=max(50,np.flatnonzero(np.isfinite(obs))[0]);use=slice(offset,end+1)
    assert np.all(np.isfinite(obs[use]))
    if tag!='odd':
        def rel(z):
            u=CubicSpline(t[use],z[use])(arrival)
            return u-u[0]
        early_obs,early_ref=map(rel,[obs,ref])
        sr=early(early_ref)+[rate(ref,480,end)]
        so=early(early_obs)+[rate(obs,480,end)]
        root=rms(early_obs-early_ref)
    else:
        sr=[rate(ref,a,end) for a in [540,600]]
        so=[rate(obs,a,end) for a in [540,600]]
        root=rms((obs-ref)[540:end+1])
    return dict(end=end,rms=root,final=obs[end],target=ref[end],maxerr=max(abs(np.subtract(sr,so))),**{f'ref{i}':s for i,s in enumerate(sr+[np.nan]*(4-len(sr)))},**{f'y{i}':s for i,s in enumerate(so+[np.nan]*(4-len(so)))})
def main():
    targets={r:reference(r) for r in ['replay','uniform','return_','inverse']}
    targets['odd']=(targets['return_']-targets['inverse'])/2
    scale=1e6/(phases(ref.t)[0,-1]/1080)
    allrows=[];raw={};audit=[]
    for method in ['txt','charged','oriented']:
        for r in ['uniform','replay','return_','inverse']:
            if r=='uniform' and method!='txt':continue
            p=streams(r,method)
            if method=='txt' and r!='uniform':
                assert max(abs(p[0]-streams('uniform','txt')[0]))<1.e-8
                assert max(abs(p[2]-streams('uniform','txt')[2]))<1.e-8
            for n in [0,1,-3]:
                z,v=analyze(p,n)
                j=np.arange(540,721+min(n,0))
                k=j-min(n,0)
                q=p[3,j]
                width=8 if n==-3 else 4
                left=p[2,k-width+1];right=p[2,k]
                for i in [400,540,600,720]:
                    a,b=analyze(p[:,:i+1],n)
                    assert abs(a[-1+min(n,0)]-z[i+min(n,0)])<1.e-9
                    assert abs(b[-1+min(n,0)]-v[i+min(n,0)])<1.e-9
                audit.append(dict(method=method,r=r,n=n,earlier=int(sum(q<left)),later=int(sum(q>right)),events=len(j),minlag=min(right-q),maxlag=max(right-q)))
                raw[method,r,n]=(z*scale,v*1.e6)
        for n in [0,1,-3]:
            raw[method,'odd',n]=tuple((a-b)/2 for a,b in zip(raw[method,'return_',n],raw[method,'inverse',n]))
            for r in ['uniform','replay','odd']:
                if (method,r,n) not in raw:continue
                z,v=raw[method,r,n]
                row=compare_rows(r,z,targets[r],n)
                alarms=v[np.array([380,480,560,720])+min(n,0)]
                allrows.append(dict(method=method,r=r,n=n,**row,**dict(zip(['v380','v480','v560','v720'],alarms))))
                print(method,r,n,'slopes',np.round([row['y'+str(i)]for i in range(4)],3),'ref',np.round([row['ref'+str(i)]for i in range(4)],3),'RMS',round(row['rms'],2),'end',round(row['final'],2),round(row['target'],2),'trend',np.round(alarms,1))
            for other in ['txt',method]:
                row=compare_rows('replay',raw[method,'replay',n][0],targets['uniform'] if other=='txt' else raw['txt','uniform',n][0],n)
                print('replay',method,n,'against',('source oracle' if other=='txt' else 'source causal'),'RMS',round(row['rms'],2),'delta',np.round([row[f'y{i}']-row[f'ref{i}'] for i in range(4)],3))
                if method=='txt':break
    store('audit.csv',audit);store('scores.csv',allrows)
if __name__=='__main__':main()
