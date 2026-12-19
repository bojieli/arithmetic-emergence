from assess import *
def fit(pos,ph,lo,hi):
    sel=(ph>=lo)&(ph<=hi)
    assert sum(sel)>12 and ph[-1]>hi
    u=ph[sel]-.5*(lo+hi)
    M=np.column_stack([np.ones(len(u)),u,u*u/2])
    H=np.column_stack([np.sin(2*u),np.cos(2*u)])
    plain=np.linalg.lstsq(M,pos[sel],rcond=None)[0]
    extra=np.linalg.lstsq(np.column_stack([M,H,u[:,None]*H]),pos[sel],rcond=None)[0]
    return np.r_[plain[1:3],extra[1:3]]
def quantify(q,lo,hi):
    a=[fit(*p,lo,hi)for p in q]
    b=(a[1]-a[2])/.0006
    return [(a[0][j],b[j+1])for j in (0,2)]
def main():
    banks={key:get(*key)[1]for key in keys}
    dense={}
    for key,b in banks.items():
        z=L.track(b,t,24)
        dense[key]=(z[:,0],L.ticks(z[:,1:])[:,1])
    w=np.polyfit(t[40:201],dense['0','0'][1][40:201],1)[0]
    h0=(S.U/w)**2
    print('rest and external h',w,h0)
    rows=[]
    for rep,tt in [(-1,t)]+[(rep,tt)for end,rep,tt in masks()if end==240]:
        for k in ['.40','.48']:
            sparse=[];sub=[]
            for g in ['0','.0003','-.0003']:
                z=L.track(banks[k,g],tt,24)
                sparse.append((z[:,0],L.ticks(z[:,1:])[:,1]))
                sub.append(tuple(x[tt]for x in dense[k,g]))
            for name,q in [('local',sparse),('ref',sub)]:
                for lo,hi in [(14,62),(20,56)]:
                    for kind,(s,a) in zip(['plain','harm'],quantify(q,lo,hi)):
                        H=-a-2*s*s
                        rows.append(dict(k=k,rep=rep,name=name,kind=kind,lo=lo,s=s,A=a,H=H,err=-a/(h0+2*s*s)-1,herr=H/h0-1))
    write('intrinsic.csv',rows)
    print('k lo tracker model dense slope, curvature, H, error%; sparse H median, error 5/50/95%, pass fraction')
    for k in ['.40','.48']:
        for lo in [14,20]:
            for name in ['local','ref']:
                for kind in ['plain','harm']:
                    x=[z for z in rows if z['k']==k and z['name']==name and z['lo']==lo and z['kind']==kind]
                    err=np.array([z['err']for z in x[1:]])
                    print(k,lo,name,kind,*(round(x[0][tag],6)for tag in ['s','A','H']),round(100*x[0]['err'],4),round(np.median([z['H']for z in x[1:]]),4),np.round(100*np.percentile(err,[5,50,95]),3),sum(abs(err)<.02))
if __name__=='__main__':main()
