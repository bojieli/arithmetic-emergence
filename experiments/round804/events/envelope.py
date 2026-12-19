from events import *
def bounds(z,p,g):
    # shortest and longest augmentations across an acyclic graph, all observed subsequences
    lo=np.zeros(len(p));hi=np.zeros(len(p))
    j=np.arange(1,len(p));K=np.arange(1,g+1)
    q=np.maximum(0,j[:,None]-K)
    v=angle(z[q],z[j,None,:])-(p[j,None]-p[q])
    for i,jj in enumerate(j):
        lo[jj]=min(lo[q[i]]+v[i]);hi[jj]=max(hi[q[i]]+v[i])
    return lo,hi
def compare(f,tag,g):
    z=traces(f)[0];p=read(f,24)[0]
    z=z[40:];p=p[40:]
    lo,hi=bounds(z,p,g)
    for n in [160,200]:
        a,b=np.min(lo[:n+1]),np.max(hi[:n+1])
        k=np.floor(p[n]/(2*np.pi))
        yield dict(tag=tag,gap=g,end=n+40,minwalk=a,maxwalk=b,peak=max(-a,b),minend=lo[n],maxend=hi[n],
                   mincount=np.floor((p[n]+lo[n])/(2*np.pi))-k,maxcount=np.floor((p[n]+hi[n])/(2*np.pi))-k)
if __name__=='__main__':
    rows=[row for f,t in files().items() for g in range(1,11) for row in compare(f,t,g)]
    with open('bounds.csv','w') as fp:
        w=csv.DictWriter(fp,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    for j in [200,240]:
        for g in range(1,11):
            t=[x for x in rows if x['gap']==g and x['end']==j]
            q=max(t,key=lambda a:a['peak'])
            print(j,g,'max',round(q['peak'],7),q['tag'],'possible slips',sum(x['peak']>=np.pi for x in t),'count mismatch',sum(x['mincount']<0 or x['maxcount']>0 for x in t))
