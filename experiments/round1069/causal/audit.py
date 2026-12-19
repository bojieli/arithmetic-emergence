from study import *
def rms(x):return np.mean(x*x)**.5
def check():
    n=0;worst=0;gap=0
    for r in cases:
        for name in (['high']if r==970 else ['high','low']):
            for q in 'lmp':
                a,x=load(r,q,name,1)
                dense=batch(a,x,q)
                for kind in ['phase','random','wide']:
                    for seed in range(1069,1089):
                        ix=schedule(x,kind,seed)
                        y=stream(a,x[ix])
                        err=abs(y-batch(a,x[ix],q)[:,:2]).max()
                        assert err<1.e-8
                        worst=max(worst,err)
                        n+=len(ix)
                        gap=max(gap,max(np.diff(ix)))
                print(r,name,q,n,worst,gap,flush=True)
if __name__=='__main__':check()
