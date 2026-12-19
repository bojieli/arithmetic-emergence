import json, math, sys
M1=0.359201; M2=math.sqrt((5-math.sqrt(5))/16)
W={"r441_w0.388200":0.388200,"r441_w0.391000":0.391000}
for name,w in W.items():
    pred=abs(math.pi/(2*w-M1-M2))
    try:
        ts=[];y=[]
        for line in open("/public-tools/r410/runs/%s.light.jsonl"%name):
            try: d=json.loads(line)
            except Exception: continue
            if all(k in d for k in ("t","N1","N2")): ts.append(d["t"]); y.append(d["N1"]+d["N2"])
    except FileNotFoundError:
        print("%s pending" % name); continue
    if len(ts)<40: print("%s t=%s (need more)" % (name, ts[-1] if ts else 0)); continue
    need=10*pred
    n=len(ts); dt=ts[1]-ts[0]
    mt=sum(ts)/n; my=sum(y)/n
    sxx=sum((t-mt)**2 for t in ts); sxy=sum((t-mt)*(v-my) for t,v in zip(ts,y))
    sl=sxy/sxx
    d=[v-(my+sl*(t-mt)) for t,v in zip(ts,y)]
    den=sum(x*x for x in d) or 1.0
    ac=[(lag*dt, sum(d[i]*d[i+lag] for i in range(n-lag))/den) for lag in range(2,n//2)]
    pk=sorted([(L,v) for i,(L,v) in enumerate(ac[1:-1],1) if v>ac[i-1][1] and v>ac[i+1][1] and v>0.30],
              key=lambda z:-z[1])[:3]
    ready = "READY" if ts[-1]>=need else "t=%.0f/%.0f"%(ts[-1],need)
    pkstr = ", ".join("%.0f(%.2f)"%(L,v) for L,v in pk) or "none>0.30"
    verdict=""
    if pk and ts[-1]>=need:
        best=min(pk,key=lambda z:abs(z[0]-pred))
        verdict = "  >>> predicted %.0f measured %.0f ratio %.2f %s" % (
            pred,best[0],best[0]/pred,"MATCH" if 0.75<best[0]/pred<1.33 else "MISMATCH")
    print("%s w=%.4f pred=%.0f %s peaks: %s%s" % (name,w,pred,ready,pkstr,verdict))
