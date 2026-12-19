import json, math
def series(name):
    ts=[];tot=[]
    try:
        for line in open("/public-tools/r410/runs/%s.light.jsonl" % name):
            try: d=json.loads(line)
            except Exception: continue
            if all(k in d for k in ("t","N1","N2")): ts.append(d["t"]); tot.append(d["N1"]+d["N2"])
    except FileNotFoundError: return None
    return ts,tot
for name,lbl in (("r439_orig_j38","25 comp, L=512"),("r440_ny5_orig","125 comp, L=384")):
    r=series(name)
    if r is None or len(r[0])<40: print("%-22s insufficient" % lbl); continue
    ts,y=r
    # detrend linearly, then autocorrelate to find the dominant period
    n=len(ts); mt=sum(ts)/n; my=sum(y)/n
    sxx=sum((t-mt)**2 for t in ts); sxy=sum((t-mt)*(v-my) for t,v in zip(ts,y))
    sl=sxy/sxx
    d=[v-(my+sl*(t-mt)) for t,v in zip(ts,y)]
    dt=ts[1]-ts[0]
    best=None; ac=[]
    for lag in range(2, n//2):
        num=sum(d[i]*d[i+lag] for i in range(n-lag)); den=sum(x*x for x in d)
        ac.append((lag*dt, num/den))
    # first local maximum after the autocorrelation first goes negative
    neg=False; peak=None
    for L,v in ac:
        if v<0: neg=True
        elif neg and peak is None:
            peak=L
        if neg and peak is not None and v< (0.0): break
    # refine: largest autocorrelation among lags after first zero crossing
    after=[(L,v) for L,v in ac if neg and L>=(peak or 0)]
    if after:
        Lbest,vbest=max(after,key=lambda z:z[1])
        print("%-22s  t_end=%-7.0f  dominant period ~ %.0f  (autocorr %.2f)" % (lbl, ts[-1], Lbest, vbest))
        print("%-22s  -> a trustworthy fit needs t_end >= ~5 periods = %.0f ; current %s" % (
            "", 5*Lbest, "OK" if ts[-1]>=5*Lbest else "TOO SHORT"))
    else:
        print("%-22s  no clear period in range" % lbl)
