import json, math
ts=[];tot=[];F=[];nl=[];E=[]
for line in open("/public-tools/r410/runs/r439_orig_j38.light.jsonl"):
    try: d=json.loads(line)
    except Exception: continue
    if all(k in d for k in ("t","N1","N2","E")):
        ts.append(d["t"]); tot.append(d["N1"]+d["N2"]); E.append(d["E"])
        F.append(d.get("F")); nl.append(d.get("nl"))
def latefit(y,lbl):
    h=len(ts)//2; lt=ts[h:]; ly=[v for v in y[h:]]
    pairs=[(t,v) for t,v in zip(lt,ly) if v is not None and v==v]
    if len(pairs)<20: print("   %-22s insufficient" % lbl); return
    lt=[p[0] for p in pairs]; ly=[p[1] for p in pairs]
    mt=sum(lt)/len(lt); my=sum(ly)/len(ly)
    sxx=sum((t-mt)**2 for t in lt); sxy=sum((t-mt)*(v-my) for t,v in zip(lt,ly))
    sl=sxy/sxx
    res=[v-(my+sl*(t-mt)) for t,v in zip(lt,ly)]
    se=(sum(q*q for q in res)/(len(res)-2))**.5/math.sqrt(sxx)
    print("   %-22s late mean %.4f   slope %+.3e +- %.1e  (%.1f sig)   relative %+.2e/t" % (
        lbl, my, sl, se, abs(sl)/se if se else 0, sl/my if my else 0))
print("r439_orig_j38, t=0..%.0f  (box is PERIODIC: nothing can leave it)\n" % ts[-1])
latefit(tot,"total charge N1+N2")
latefit(E,"total energy")
latefit(F,"bound fraction F")
nls=[v for v in nl if v is not None]
print("\n   object present (nl>=1) in %d of %d samples ; nl ever 0: %s" % (
    sum(1 for v in nls if v and v>=1), len(nls), any(v==0 for v in nls)))
Fs=[v for v in F if v is not None and v==v]
print("   F: first %.4f  last %.4f  min %.4f  max %.4f  mean(last half) %.4f" % (
    Fs[0],Fs[-1],min(Fs),max(Fs),sum(Fs[len(Fs)//2:])/len(Fs[len(Fs)//2:])))
