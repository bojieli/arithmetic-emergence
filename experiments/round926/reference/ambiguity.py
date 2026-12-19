from one import *
def main():
    f,r=data()
    targets=contrast(slopes(t,f[:,1])),contrast(slopes(t,r))
    ref=calibration([donor(k)for k in 'lm'])
    ids=schedules('four',np.random.default_rng(0),0)
    s=readings(ids,'l')
    # Hide co-readings. These reconstructed ages are identical in each explanation.
    obs=[]
    for r,w,q,y in s:
        obs.append((interp(ref[r],ref['c'],w,16),interp(ref[q],ref['c'],y.ravel(),16).reshape(y.shape)))
    start=None
    for d in [0.,-1e-5,1.e-5,-1.e-4,1.e-4]:
        cs=[];deltas=[];order=[]
        for i,((x,V),idx) in enumerate(zip(obs,ids)):
            xv=x*(1+(d if i==3 else 0))
            ok=np.isfinite(xv)&np.isfinite(V).all(0)
            assert np.all(np.diff(V[:,ok],axis=1)>0)
            if not i:goal=xv
            order.extend(zip(idx[ok],xv[ok]))
            z=[interp(xv[ok],(v-xv)[ok],goal,4) for v in V]
            deltas.append(np.array(z))
        gap=min(np.diff([x for k,x in sorted(order)]))
        assert gap>0
        D=deltas[3]-deltas[2]-deltas[1]+deltas[0]
        slopes0=np.ravel([rates0(goal,y*1e6,ids[0])for y in D])
        if start is None:start=slopes0
        print('relative distortion ppm',d*1e6,'minimum interleaved label gap',gap,'change in contrasts ppm',np.round(np.percentile(slopes0-start,[0,50,100]),4),'RMS to prediction',np.mean((slopes0-targets[0])**2)**.5)
if __name__=='__main__':main()
