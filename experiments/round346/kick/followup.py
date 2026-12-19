from score import *
from gentle import jobs

def stability(name,ref):
    t,x,p,*_=read(name);b=phase(read(ref)[2]);a=phase(p)
    v=[2*(y-z)for z,y in zip(x,x[1:])]
    tau=[0]+list(itertools.accumulate(.5*m.sqrt(1-w*w)for w in v))
    obs=[interp(b,t,h)for h in a]
    windows=[]
    for i0,j0 in ((160,240),(240,320),(320,400)):
        pairs=[]
        for j in range(i0*2,j0*2+1):
            def metrics(i):
                ratio=1+(tau[j]-tau[i]-obs[j]+obs[i])/(t[j]-t[i]-tau[j]+tau[i])
                age=max(abs(obs[k]-tau[k]-obs[i]+tau[i])for k in range(i,j+1))/(tau[j]-tau[i])
                return ratio,age
            pairs.append([metrics(i) for i in (0,200)])
        windows.append(dict(span=[i0,j0],passed=sum(all(.95<=r<=1.05 and a<.01 for r,a in pair)for pair in pairs),count=len(pairs),
            bounds=[[f(pair[i][0] for pair in pairs)for f in (min,max)]for i in (0,1)]))
    print(name,windows)
    return windows

if __name__=='__main__':
    follow=[]
    for d in (4,6):
        for name,k in jobs(d).items():
            follow.append(summary(name,f'gentle{d}-rest',100,k[9]))
    for name in ('audit90','audit0','small'):
        follow.append(summary(name,'small' if name=='small' else 'audit0',60))
    stab={}
    for d in (4,6):
        name,ref=f'long{d}-10-16',f'long{d}-rest'
        for end in (160,240,320,400):
            follow.append(summary(name,ref,100,24,end))
        stab[name]=stability(name,ref)
    for z in follow:
        assert z['minStep']>0 and not z['referenceTimeExcess']
        show(z)
    json.dump(dict(follow=follow,stability=stab),open('followup.json','w'),indent=1)
