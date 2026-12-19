import json, math
def series(name):
    ts=[];tot=[];nl=[];F=[]
    try:
        for line in open("/public-tools/r410/runs/%s.light.jsonl" % name):
            try: d=json.loads(line)
            except Exception: continue
            if all(k in d for k in ("t","N1","N2")):
                ts.append(d["t"]); tot.append(d["N1"]+d["N2"]); nl.append(d.get("nl")); F.append(d.get("F"))
    except FileNotFoundError: return None
    return ts,tot,nl,F
print("rule=orig, same object (sol1.0), dx=2.0, pinned -- only the box differs\n")
print("%-14s %-6s %-8s %-9s %-11s %-12s %s" % ("run","L","n","t_end","sum end","late rel/t","e-folding"))
for n_,N in (("r441_box256",256),("r441_box384",384),("r441_box512",512),("r439_orig_j38",256)):
    r=series(n_)
    if r is None: print("%-14s %-6d  no data yet" % (n_,N*2)); continue
    ts,tot,nl,F=r
    if len(ts)<20: print("%-14s %-6d %-8d only %d samples" % (n_,N*2,len(ts),len(ts))); continue
    h=len(ts)//2; lt,ly=ts[h:],tot[h:]
    mt=sum(lt)/len(lt); my=sum(ly)/len(ly)
    sxx=sum((t-mt)**2 for t in lt); sxy=sum((t-mt)*(v-my) for t,v in zip(lt,ly))
    sl=sxy/sxx; rel=sl/my
    res=[v-(my+sl*(t-mt)) for t,v in zip(lt,ly)]
    se=(sum(q*q for q in res)/(len(res)-2))**.5/math.sqrt(sxx)
    print("%-14s %-6d %-8d %-9.0f %-11.3f %+.3e  %.2e (%.1f sig)" % (
        n_, N*2, len(ts), ts[-1], tot[-1], rel, (-1/rel if rel<0 else float('inf')), abs(sl)/se if se else 0))
