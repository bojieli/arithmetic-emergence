from extension import *
def trigger(f,tag,g,ts):
    x=load(f);p=read(f,24)[0]
    a=center(x)
    u=a/np.linalg.norm(a,axis=1,keepdims=True)
    trigger=(u@u.T)<=np.cos(np.pi/4)
    keys=[];status=[]
    for t in ts:
        history=[-1]*6+[t[0]]
        for k in t[1:]:
            keys.append(history+[k])
            status.append(trigger[history[-1],k])
            if status[-1]:history=history[1:]+[k]
    idx,inv=np.unique(np.array(keys),axis=0,return_inverse=True)
    status=np.array(status)
    z=delta(np.where((idx>=0)[:,:,None],x[idx],0.),'unit',idx>=0)[inv.ravel()]
    stats={200:[],240:[]}
    j=0
    for t in ts:
        s=slice(j,j+len(t)-1)
        phase=np.r_[0.,z[s]+np.r_[0.,np.cumsum(z[s]*status[s])[:-1]]]
        j+=len(t)-1
        for end in stats:
            m=t<=end
            err=phase[m]-p[t[m]]
            stats[end].append([max(abs(err)),np.floor(phase[m][-1]/(2*np.pi))-np.floor(p[end]/(2*np.pi)),np.min(np.diff(phase[m]))])
    for end in stats:
        d,e,r=np.array(stats[end]).T
        yield dict(tag=tag,g=g,end=end,N=len(d),nslip=sum(d>=np.pi),nfail=sum(d>=.25),nwrong=sum(e!=0),nreverse=sum(r<=0),peak=max(d))
if __name__=='__main__':
    rng=np.random.default_rng(811)
    rows=[]
    for g in [1,5,7]:
        ts=masks(g,rng)
        results=[z for f,tag in files().items()for z in trigger(f,tag,g,ts)]
        rows.extend(results)
        save('trigger',rows)
        for end in [200,240]:
            a=[z for z in results if z['end']==end]
            print('cap',g,end,*[sum(z[k]for z in a)for k in ['N','nslip','nfail','nwrong','nreverse']],max(z['peak']for z in a),flush=True)
