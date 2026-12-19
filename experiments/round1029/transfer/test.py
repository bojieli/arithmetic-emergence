from train1029 import *
import csv
methods=['raw','baseline','bound5','carrier','lag','physical','selected','selected6','selectedK']
def test(q,r):
    z=np.load(f'../../round1008/joint/loaded_{q}_0.0625.npz')if r==1008 else np.load(f'../../round{r}/'+('rate/'if r==1027 else 'asymmetric/')+q+'.npz')
    a=rest(q)
    if r!=1008:a=np.vstack([a,np.load(f'../../round1028/asymmetric/extra_{q}.npy')])
    co=np.load('coeff_'+q+'.npy')
    t=np.arange(2185)
    u=lambda t0,w:np.sin(np.pi*np.clip((t-t0)/w,0,1))**6
    if r==1008:b=np.load('../../round1008/joint/drive.npz')['b'][t]*E
    else:b=E*(u(240,560)if r==1027 else u(240,760)-1.25*u(580,280))
    for sign in [1,-1]:
        x=z[str(float(sign))if r==1008 else str(sign)]
        for seed in range(1027,1048):
            ix=indices(len(t),'dense'if seed==1027 else 'random',seed)
            y,H,e=record(a,x,b*sign,ix)
            corrected=np.column_stack([np.zeros(len(y)),H[:,:54]@co.T])
            if seed==1027:
                n=len(y)//2
                _,short,_=record(a,x[:n],b*sign,ix[:n])
                assert abs(short-H[:n]).max()<1.e-8
            shift=1.e6*(e[:,None]-corrected)
            for i,m in enumerate(methods):
                late=shift[(ix>=2096)&(ix<=2176),i]
                yield [r,q,sign,seed,m,np.mean(shift[:,i]**2)**.5,late.mean(),abs(shift[:,i]).max(),np.min(np.diff(y-corrected[:,i]))]
if __name__=='__main__':
    rows=[]
    for r in [1028,1027,1008]:
        for q in ('lp'if r==1008 else 'lmp'):rows.extend(test(q,r))
        for dense in [True,False]:
            print(r,'dense',dense,'columns',methods,flush=True)
            X=np.array([row[5:] for row in rows if row[0]==r and (row[3]==1027)==dense]).reshape(-1,len(methods),4)
            if dense:print('per sign W M P RMS and late',X[:,:,0].round(2),X[:,:,1].round(2))
            print('trajectory',np.mean(X[:,:,0]**2,0)**.5)
            print('late',abs(X[:,:,1]).mean(0))
            print('min increments',X[:,:,3].min(0))
    with open('detail.csv','w')as f:
        w=csv.writer(f);w.writerow('R q sign seed method rms late max increment'.split());w.writerows(rows)
