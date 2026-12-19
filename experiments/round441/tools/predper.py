import json, math
W={"r439_orig_j38":0.394592,"r439_orig_j44":0.385336}
M1,M2=0.3594,0.4156
def peaks(name):
    ts=[];y=[]
    for line in open("/public-tools/r410/runs/%s.light.jsonl" % name):
        try: d=json.loads(line)
        except Exception: continue
        if all(k in d for k in ("t","N1","N2")): ts.append(d["t"]); y.append(d["N1"]+d["N2"])
    n=len(ts); dt=ts[1]-ts[0]
    mt=sum(ts)/n; my=sum(y)/n
    sxx=sum((t-mt)**2 for t in ts); sxy=sum((t-mt)*(v-my) for t,v in zip(ts,y))
    sl=sxy/sxx
    d=[v-(my+sl*(t-mt)) for t,v in zip(ts,y)]
    den=sum(x*x for x in d)
    ac=[(lag*dt, sum(d[i]*d[i+lag] for i in range(n-lag))/den) for lag in range(2,n//2)]
    pk=[(L,v) for i,(L,v) in enumerate(ac[1:-1],1) if v>ac[i-1][1] and v>ac[i+1][1] and v>0.30]
    return ts[-1], sorted(pk,key=lambda z:-z[1])[:5]
print("PREDICTION  period = 2*pi / |2w - m1 - m2| / 2   (charge is quadratic -> twice the amplitude beat)\n")
for name,w in W.items():
    mism = 2*w - M1 - M2
    pred = abs(2*math.pi/mism)/2 if mism else float('inf')
    try: tend, pk = peaks(name)
    except FileNotFoundError: print("%s: no data" % name); continue
    print("%s   w=%.6f   2w-m1-m2 = %+.6f   PREDICTED period %.0f" % (name,w,mism,pred))
    print("   t_end=%.0f   measured peaks: %s" % (tend, ", ".join("%.0f(%.2f)"%(L,v) for L,v in pk)))
    if pk:
        best=min(pk,key=lambda z:abs(z[0]-pred))
        print("   closest measured to prediction: %.0f  -> ratio %.2f   %s" % (
            best[0], best[0]/pred, "MATCH" if 0.8<best[0]/pred<1.25 else "NO MATCH"))
    print()
