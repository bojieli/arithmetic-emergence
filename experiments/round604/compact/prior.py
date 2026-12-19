from recover import *
def trials(model,cases,raw,idx,ids,offset=17):
 vals=[]
 for i in idx:
    t=(i*29+offset)%121;gain=.8+i*.02
    y=raw[t:t+361,:,i]*gain
    out=solve(model,y,ids)
    D,L,R,b,Y,T,G,ratio,*_=out
    c=cases[i];l,r=[complex(*c[k]) for k in ('left','right')]
    e=max(abs(l-L),abs(r-R))
    z=min(e,max(abs(l-R),abs(r-L)))
    vals.append([T-400-t,D-c['distance'],G-gain,e,z,ratio])
 return np.array(vals)
if __name__=='__main__':
 p,y=known();ds=tuple(d for d in [260,270,280,290] if Path(f'../cpu{d}/template15_0.npz').exists())
 print(ds)
 if len(ds)<2:exit()
 for calibrated in [False,True]:
    model=Response(ds)
    if calibrated:model.correct(p[:15],y[...,:15],2)
    for ids in [[0,1,2,3],[0,2,3],[0,2],[0,1],[0],[1]]:
        v=trials(model,p,y,range(15,20),ids)
        print(calibrated,ids,'max',abs(v).max(0),'min ratio',v[:,-1].min())
        if len(ids)==1:print(v)
