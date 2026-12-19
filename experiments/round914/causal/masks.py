from compare914 import *
def main():
    f,r=data()
    forecast=slopes(t,f[:,1])
    truth=slopes(t,r)
    rng=np.random.default_rng(914)
    cases=[('stride2',[t[::2]]),('stride3',[t[::3]])]+[(f'gap{cap}',[np.unique(np.minimum(np.r_[0,np.cumsum(rng.integers(1,cap+1,720))],720))for _ in range(100)])for cap in [2,5]]
    rows=[]
    for name,masks0 in cases:
        for det in ['charged','oriented']:
            scores={n:[]for n in [0,-3]}
            for ids in masks0:
                p=collect(ids,det,0)
                for n in scores:
                    x,z,v=solve(ids,p,n)
                    alarms=alarm(ids,p,z,v,n)
                    scores[n].append((x,alarms))
            for n in scores:
                for mode in (['shared','different'] if len(masks0)>1 else ['shared']):
                    out=[]
                    for j in range(len(masks0)):
                        x,v=map(np.stack,zip(*[(scores[n][(j+(i if mode=='different' else 0))%len(masks0)][0][i],scores[n][(j+(i if mode=='different' else 0))%len(masks0)][1][i])for i in range(5)]))
                        err,corr,passed=score(x,forecast)
                        err2,_,_=score(x,truth)
                        rev=np.all((v[:,0]<0)&(v[:,2]>0)&(v[:,3]>0))
                        out.append(dict(name=name,method=det,n=n,mode=mode,j=j,err=err,corr=corr,passed=passed,errR36=err2,rawRMS=np.mean((x[:,:3]-truth[:,:3])**2)**.5,reversal=int(rev)))
                    rows.extend(out)
                    print(name,det,n,mode,'N pass rev',len(out),sum(q['passed']for q in out),sum(q['reversal']for q in out),'rms5/50/95',np.round(np.percentile([q['err']for q in out],[5,50,95]),3),'median r, raw RMS',np.round(np.median([[q['corr'],q['rawRMS']]for q in out],axis=0),4),flush=True)
    store('masks.csv',rows)
if __name__=='__main__':main()
