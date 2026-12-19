import json, math
def series(name):
    ts=[];tot=[]
    for line in open("/public-tools/r410/runs/%s.light.jsonl" % name):
        try: d=json.loads(line)
        except Exception: continue
        if all(k in d for k in ("t","N1","N2")): ts.append(d["t"]); tot.append(d["N1"]+d["N2"])
    return ts,tot
def latefit(ts,tot,frac=0.5):
    h=int(len(ts)*frac); lt,ly=ts[h:],tot[h:]
    mt=sum(lt)/len(lt); my=sum(ly)/len(ly)
    sxx=sum((t-mt)**2 for t in lt); sxy=sum((t-mt)*(v-my) for t,v in zip(lt,ly))
    sl=sxy/sxx
    r=[v-(my+sl*(t-mt)) for t,v in zip(lt,ly)]
    sd=(sum(q*q for q in r)/(len(r)-2))**.5
    return sl, sl/my, sd/math.sqrt(sxx), my, lt[0]
for name,comp in (("r439_orig_j38","25"),("r440_ny5_orig","125")):
    try: ts,tot=series(name)
    except FileNotFoundError: print(name,"no data"); continue
    if len(ts)<20: print("%s only %d samples" % (name,len(ts))); continue
    sl,rel,se,my,t0=latefit(ts,tot)
    print("%-16s (%s comp)  n=%4d  t=0..%-6.0f   late fit from t=%.0f" % (name,comp,len(ts),ts[-1],t0))
    print("                  sum: %.3f -> %.3f   late d(sum)/dt = %+.3e +- %.1e" % (tot[0],tot[-1],sl,se))
    print("                  relative %+.3e per unit t   -> e-folding %.3e" % (rel, -1/rel if rel<0 else float('inf')))
    print("                  significance %.1f sigma" % (abs(sl)/se if se else 0))
