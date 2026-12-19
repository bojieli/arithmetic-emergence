from score import *
D=c2/(1+.20890894205034952)
lam=(5-math.sqrt(5))/2
mass2=D*.20890894205034952*lam
def expected(row):
 dx=math.tau/row['L']
 chi=(1+4*((math.sqrt(5)-1)/4)**2)/5 if row['q'] else 1
 grad=c2*(2*math.sin(dx/2)/dx)**2
 om2=grad+mass2
 arg=math.sqrt(om2)*.8
 return row['amp']**2*chi/8*(om2*math.sin(arg)**2-(mass2+grad*math.cos(dx))*math.cos(arg)**2)
rows=json.loads(Path('results.json').read_text())
for t in ('array','array-off'):
 panel=[r for r in rows if r['tag']==t]
 print(t,len(panel),max(abs(complex(*r['r'])/expected(r)-1) for r in panel))
for q in [1,-1,0]:
 panel=[r for r in rows if r['q']==q and r['L']==20 and r['tag']=='local' and r['target']!=None]
 print(q,'uncalibrated hits',sum(x[3]==r['target'] for r in panel for x in r['loc']))
