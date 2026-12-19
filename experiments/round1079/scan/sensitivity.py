from score import *
def inspect():
 rows=list(csv.DictReader(open('all.csv')))
 for d in sorted({int(r['d']) for r in rows}):
    for q in 'lmp':
        sub=[r for r in rows if r['q']==q and int(r['d'])==d and r['dt']=='0.02']
        if not sub:continue
        print(q,d,'err% R36 45/21/65 R28 R42',*[round(float(r['unitPct']),5) for r in sub],'joint',*[round(float(r['jointPct']),5) for r in sub])
    sub=[r for r in rows if int(r['d'])==d and r['dt']=='0.02' and r['span']=='45']
    print('all apertures d',d,'unit% interval with late',max(max(float(r[k]) for k in ['unitL','lateL']) for r in sub),min(min(float(r[k]) for k in ['unitU','lateU']) for r in sub))
 for r in rows:
    if r['dt']=='0.01':
        o,=[s for s in rows if s['dt']=='0.02' and all(s[k]==r[k] for k in ['d','q','R','span'])]
        print(r['q'],r['d'],r['R'],r['span'],'dt compare',*[f"{k} {float(o[k]):.6g} {float(r[k]):.6g} delta {float(r[k])-float(o[k]):.6g}" for k in ['K','B','unitPct','jointPct','exactPct','velocity','rateFixed','rateUnit']])
if __name__=='__main__':inspect()
