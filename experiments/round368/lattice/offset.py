from analyze import *
rows=[]
for name in names():
 if not name.startswith(('empty','q','longbare','widebare','period','isol','noseed','sys','long16','long20','wide16','wide20')):continue
 cfg,a,y,m,A,B=get(name)
 N,R,dt,T,samp,bc,lin,amp,seed,damp,width=cfg['args']
 if lin:continue
 m,nom,B=np.fromfile(f'profile{R}.bin',count=3)
 delta=2*(R/4.63519)/(.108513*(N/2-16)) if bc==1 and seed==0 else 0
 for d in traces(name):
  if d['window'] not in ('fourth','settled','late'):continue
  rows.append(dict(name=name,R=R,N=N,window=d['window'],s=d['s'],sbar=d['sbar'],detune=d['detune'],delta=delta,corrected=d['detune']+delta,energy=d['export_end']*d['E0']*B/nom,neutral=d.get('ex0_end',np.nan)*d['E0']*B/nom,expected=2-delta/2 if delta else 0,h2=d['h2'],J2=d.get('J2',np.nan)))
write(rows,'offset.csv')
for r in rows:print(r['name'],r['window'],*['%.6g'%r[k]for k in ['s','sbar','detune','delta','corrected','energy','neutral','expected','h2','J2']])
