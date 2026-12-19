import json, math
for name in ("r440_ny5_orig","r439_orig_j38"):
    ts=[];y=[]
    try:
        for line in open("/public-tools/r410/runs/%s.light.jsonl" % name):
            try: d=json.loads(line)
            except Exception: continue
            if all(k in d for k in ("t","N1","N2")): ts.append(d["t"]); y.append(d["N1"]+d["N2"])
    except FileNotFoundError: continue
    if len(ts)<60: continue
    n=len(ts); dt=ts[1]-ts[0]
    mt=sum(ts)/n; my=sum(y)/n
    sxx=sum((t-mt)**2 for t in ts); sxy=sum((t-mt)*(v-my) for t,v in zip(ts,y))
    sl=sxy/sxx
    d=[v-(my+sl*(t-mt)) for t,v in zip(ts,y)]
    den=sum(x*x for x in d)
    ac=[(lag*dt, sum(d[i]*d[i+lag] for i in range(n-lag))/den) for lag in range(2,n//2)]
    # all local maxima with autocorr > 0.3
    peaks=[(L,v) for i,(L,v) in enumerate(ac[1:-1],1) if v>ac[i-1][1] and v>ac[i+1][1] and v>0.30]
    print("=== %s  (t=0..%.0f, %d samples) ===" % (name, ts[-1], n))
    print("   detrended swing: min %+.3f  max %+.3f  (peak-to-peak %.3f on a mean of %.2f)" % (
        min(d), max(d), max(d)-min(d), my))
    if peaks:
        for L,v in sorted(peaks, key=lambda z:-z[1])[:4]:
            print("   period %7.0f   autocorr %.2f   -> 5 periods = %.0f  (have %.1f)" % (L,v,5*L,ts[-1]/L))
    else:
        print("   no autocorrelation peak above 0.30 -> no clean periodicity at this length")
    print()
