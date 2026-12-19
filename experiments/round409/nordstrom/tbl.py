import sys, glob, json
sys.argv=["x","1.7940","0.05"]
import analyze
rows=[]
for f in sorted(glob.glob('fly_*.dat')):
    try: rows.append(analyze.one(f[:-4]))
    except Exception as e: print("ERR",f,e)
hdr="%-26s %6s %6s %5s %8s %8s %7s %7s %7s %7s %7s %7s %6s %6s"%(
 "name","v0","vwin","b","alpha","alpha_w1","aNord","aNewt","aGR","rNord","rNewt","rGR","ret","Lam")
print(hdr)
for r in rows:
    if 'error' in r: continue
    g=lambda k: r.get(k,float('nan'))
    print("%-26s %6.4f %6.4f %5.0f %8.5f %8.5f %7.5f %7.5f %7.5f %7.4f %7.4f %7.4f %6.3f %6.3f"%(
     r['name'],g('v0'),g('v'),r['b'],g('alpha'),g('alpha_w1'),g('alpha_nordstrom'),g('alpha_newton'),
     g('alpha_gr'),g('ratio_nordstrom'),g('ratio_newton'),g('ratio_gr'),g('retention'),g('Lambda')))
json.dump(rows,open('flyres.json','w'))
