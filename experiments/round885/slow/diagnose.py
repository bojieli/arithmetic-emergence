from score import *
from scipy.interpolate import CubicSpline
rows=list(csv.DictReader(open('score.csv')))
def val(q,key):return float(q[key])
def filt(tag,h,dt):
 return [q for q in rows if q['tag']==tag and val(q,'h')==h and val(q,'dt')==dt]
for tag in periods:
 for s in [1,2,4,8,12,16,24,32,48,64,96]:
  sub=[r for r in filt(tag,4,.125) if val(r,'s')==s]
  if not sub:continue
  print(tag,s,'window trend,carrier,ring,phase intercept')
  for r in sub:print(r['window'],*np.round([val(r,k) for k in ('trend','peak_ppm','ring','phase_end')],4))
 print('mesh estimates')
 for s in (4,32,64,96):
  for h,dt in [(4,.125),(2,.125),(4,.0625)]:
   for r in filt(tag,h,dt):
    if val(r,'s')==s and r['window']=='main':
     print(tag,s,h,dt,*np.round([val(r,k) for k in ('trend','peak_ppm','ring','phase_end','residual')],5))
 print('R858 comparison')
 q=np.load(f'../../round858/memory/fold_{tag}_2.0_0.125_8640_10000_145.npz')
 t=np.arange(8641)
 w=q['R']*1e-6/CubicSpline(q['phase'],t)(q['phase'],1)
 u=np.load(f'{tag}_1.0_4.0_0.125_11800.npz')
 I=slice(570,5971)
 print('RMS phase difference in age microtime',np.mean(((w[I]-u['dphase'][I])*1e6/.4)**2)**.5)
