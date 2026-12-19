import sys,re
rows=[]
for l in open(sys.argv[1]):
    if not l.startswith('OK'):print(l.strip());continue
    q=dict(t.split('=') for t in l.split()[1:]);rows.append({k:float(v) for k,v in q.items()})
rows.sort(key=lambda q:(q['d'],q['J'],q['R'],q['E']))
seen=set()
for q in rows:
    key=(q['d'],round(q['J'],6),q['R'],round(q['E'],5-len(str(int(abs(q['E']))))+3))
    if key in seen:continue
    seen.add(key)
    print('d=%g J=%-10.5g R=%g h=%g  E/mJ-1=%+.5e w=%.6f rms=%.4g umax=%.4g Y0=%.5f W0=%g'%(q['d'],q['J'],q['R'],q['h'],-q['bind'],q['w'],q['rms'],q['umax'],q['Y0'],q['W0']))
