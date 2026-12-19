import json, math
PER={"r439_orig_j38":880,"r440_ny5_orig":220,"r441_box256":880,"r441_box384":880,"r441_box512":880}
print("fit window must span >=5 oscillation periods; transient (first half) discarded\n")
print("%-15s %-6s %-8s %-9s %-10s %-13s %s" % ("run","box","t_end","periods","in window","late rel/t","e-folding (sig)"))
for name in ("r439_orig_j38","r441_box256","r441_box384","r441_box512","r440_ny5_orig"):
    try:
        ts=[];tot=[]
        for line in open("/public-tools/r410/runs/%s.light.jsonl" % name):
            try: d=json.loads(line)
            except Exception: continue
            if all(k in d for k in ("t","N1","N2")): ts.append(d["t"]); tot.append(d["N1"]+d["N2"])
    except FileNotFoundError:
        print("%-15s no data" % name); continue
    if len(ts)<30: print("%-15s only %d samples" % (name,len(ts))); continue
    P=PER[name]; h=len(ts)//2; lt,ly=ts[h:],tot[h:]
    win=(lt[-1]-lt[0])/P
    mt=sum(lt)/len(lt); my=sum(ly)/len(ly)
    sxx=sum((t-mt)**2 for t in lt); sxy=sum((t-mt)*(v-my) for t,v in zip(lt,ly))
    sl=sxy/sxx; rel=sl/my
    res=[v-(my+sl*(t-mt)) for t,v in zip(lt,ly)]
    se=(sum(q*q for q in res)/(len(res)-2))**.5/math.sqrt(sxx)
    ok="OK" if win>=5 else "TOO FEW"
    ef = (-1/rel) if rel<0 else float('inf')
    print("%-15s %-6s %-8.0f %-9.1f %-10s %+.3e  %.2e (%.1f sig)" % (
        name, name[-3:], ts[-1], ts[-1]/P, "%.1f %s"%(win,ok), rel, ef, abs(sl)/se if se else 0))
