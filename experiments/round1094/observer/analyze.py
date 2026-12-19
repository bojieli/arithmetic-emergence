from decode import infer
from generate import laws,d
import numpy as np,sys,csv
def score(s,i):
 z=np.load(f'raw/{s}_{i}.npz')
 for noise,step,p,nt in [(1e-7,1,125,256),(0.,1,125,256),(1e-5,1,125,256),(1e-7,4,125,256),(1e-7,1,32,256),(1e-7,1,125,32)]:
    rng=np.random.default_rng(i+1900000)
    sh=rng.random((320,3)).argsort(1)
    truth=np.where(sh==1)[1]
    obs=z['x'][np.arange(320)[:,None],2+(sh-1)*(2 if step==4 else 1),:,:p]
    obs+=rng.uniform(-noise,noise,obs.shape)
    mid,lin,g,vel,res,loss=infer(obs,.01*step,nt)
    ids=z['target'][:p]
    order=np.mean(mid[256:]==truth[256:])
    speed=np.mean(abs(vel/z['speed'][:p]-1)<.01)
    graph=np.mean(np.all(np.sort(g)==np.sort(ids),axis=1))
    edges=np.mean((g[:,:,None]==ids[:,None,:]).any(2))
    cls=lin==int(s==2)
    row=dict(id=i,family=d['families'][i//8],law=laws[s],noise=noise,step=step,channels=p,train=nt,order=order,speed=speed,graph=graph,classok=int(cls),predlin=lin,recall=edges,velerr=np.median(abs(vel/z['speed'][:p]-1)),maxvelerr=max(abs(vel/z['speed'][:p]-1)),nrmse=res,rmse_train=loss)
    row['pass']=int(min(order,speed,graph)>=.95 and cls)
    yield row
if __name__=='__main__':
 lane=int(sys.argv[1])
 with open(f'score{lane}.csv','w') as fp:
    wr=None
    for s in range(4):
        for i in range(lane,48,4):
            for row in score(s,i):
                if wr is None:wr=csv.DictWriter(fp,fieldnames=row.keys());wr.writeheader()
                wr.writerow(row)
            fp.flush()
