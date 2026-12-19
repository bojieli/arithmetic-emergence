from extend import *
def projection(w,v):
    t,b=pulse(w)
    s=slice(380,381+w); db=np.gradient(b)
    h=np.stack([b[s],db[s]],axis=1)
    c=np.linalg.lstsq(h,v[s]*1e-6,rcond=None)[0]
    approx=h@c
    rms=lambda x:np.mean(x*x,axis=0)**.5
    return np.round(np.r_[rms(v[s]),-c[0],c[1],rms(v[s]-approx*1e6)/rms(v[s])],6)
def alt(w,n,cut=37):
    d=np.load(f'norm_414_{n}.npz')
    return evaluate(w,d,cut)
if __name__=='__main__':
    for q in ['W','M','P','414']:
        for w in [1440,2880,5760,11520]:
            v,s=predict(q,w)
            print(q,w,projection(w,v))
    for w in [11520,23040,46080,92160]:
        n=51200 if w<=23040 else 204800
        if Path(f'norm_414_{n}.npz').exists():
            v=alt(w,n)
            print('long',w,projection(w,v),'late',summary(w,v)[2:4],'cut',summary(w,v-alt(w,n,29))[:2])
