import sys,collections
from math import copysign
rows=collections.defaultdict(list)
for l in open(sys.argv[1]):
    if not l.startswith('d='):print(l.strip());continue
    q={k:float(v) for k,v in (t.split('=') for t in l.split())}
    rows[(q['d'],q['R'],q['h'])].append(q)
for key in sorted(rows):
    v=sorted(rows[key],key=lambda q:q['w']);
    # dedupe by w
    u=[v[0]]
    for q in v[1:]:
        if q['w']-u[-1]['w']>1e-9:u.append(q)
    v=u
    print('## d=%g R=%g h=%g points=%d w range %.5f..%.5f'%(key+(len(v),v[0]['w'],v[-1]['w'])))
    Jmin=min(v,key=lambda q:q['J']);print('   min J=%.6g at w=%.5f (bind=%.4e rms=%.4g)'%(Jmin['J'],Jmin['w'],Jmin['bind'],Jmin['rms']))
    # sign changes of dJ/dw
    prev=None
    for a,b in zip(v[:-1],v[1:]):
        s=copysign(1,b['J']-a['J'])
        if prev is not None and s!=prev:print('   dJ/dw sign change to %+d at w=%.5f J=%.6g bind=%.4e rms=%.4g'%(s,a['w'],a['J'],a['bind'],a['rms']))
        prev=s
    # where bind crosses zero
    for a,b in zip(v[:-1],v[1:]):
        if a['bind']*b['bind']<0:print('   E=mJ crossing at w=%.5f J=%.6g rms=%.4g'%(a['w'],a['J'],a['rms']))
    step=max(1,len(v)//14)
    for q in v[::step]+[v[-1]]:
        print('   w=%.5f J=%-11.6g E/mJ-1=%+.4e rms=%-7.4g umax=%.4g Y0=%.4f'%(q['w'],q['J'],-q['bind'],q['rms'],q['umax'],q['Y0']))
