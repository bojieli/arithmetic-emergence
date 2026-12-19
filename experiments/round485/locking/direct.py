from fit import *
def check():
    for f in sorted(Path('traces').glob('*_4_400.npz')):
        with np.load(f) as a:
            n,dt=a['n'],a['dt']
            d=a['y'][:,:,:,4]
            y=np.load(str(f).replace('4_400','None_400'))['y'][:,:,:,4]
        for h in (51,201):
            sig=d[:,:h,:]; spread=y[:,:h,:]-sig
            sig=np.concatenate([sig,sig.mean(0,keepdims=True)])
            spread=np.concatenate([spread,spread.mean(0,keepdims=True)])
            w,r,*_=fit(np.repeat(sig[:,:,:,None],7,axis=3),dt,n)
            dev=np.linalg.norm(spread,axis=1)/np.linalg.norm(sig,axis=1)
            print(f.stem,h,'pass',sum(r[:-1,:,0].max(1)<=.2),'median mismatch',np.round(np.median(dev[:-1],axis=0),4),'mean res',np.round(r[-1,:,0],4),'mean omega',np.round(w[-1,:,0],5))
if __name__=='__main__':check()
