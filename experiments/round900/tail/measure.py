from pathlib import Path
import numpy as np,csv,sys
base=Path('../../round885/slow')
sys.path.insert(0,str(base))
from score import row
def unpack(f):
 with np.load(f) as q:return {n:q[n] for n in q.files}
def do(f):
 r,w,g,m,tag,s,h,d,T=f.stem.split('_')
 R,W,G,M=map(int,[r,w,g,m]);S,H,D=map(float,[s,h,d]);T=int(T)
 q=unpack(f)
 z=unpack(next(base.glob(f'{tag}_{s}_{h}_{d}_*.npz')))
 n=T+1;z={k:a[:n] for k,a in z.items()}
 assert len(z['phase'])==n
 bg=max(abs(q['phase']-z['phase']))
 z0=390+int(S*180)
 parts=['dphase','dz','dr']
 other=dict(z)
 for k in parts:other[k]=z[k]-q[k]
 close=np.nan
 if R<0:
  twin=unpack(Path(str(f)[1:]))
  close=max(abs(twin['dphase']-other['dphase']))*1e6
 out,ins=(q,other) if R>0 else (other,q)
 for win,l,k in [('main',z0,z0+5400),('late',z0+1200,z0+5400),('short',z0,z0+3600)]:
  scores=[row(x,tag,S,H,D,T,l,k) for x in [z,out,ins]]
  v=dict(tag=tag,s=int(S),R=R,W=W,m=M,gate=G,h=H,dt=D,win=win,bg=bg,closure=close)
  for key in ['peak_ppm','phase_end','trend','ring','residual','rms']:
   for a,b in zip(['all','out','in'],scores):v[a+'_'+key]=b[key]
  v['rms_fraction']=scores[1]['rms']/scores[0]['rms']
  v['ppm_closure']=abs(scores[0]['peak_ppm']-scores[1]['peak_ppm']-scores[2]['peak_ppm'])
  yield v
records=[]
for f in sorted(Path('.').glob('*.npz')):
 if f.name.startswith('-') and not Path(str(f)[1:]).exists():continue
 records.extend(do(f))
with open('records.csv','w') as file:
 w=csv.DictWriter(file,fieldnames=records[0].keys());w.writeheader();w.writerows(records)
def table(selection):
 fields=['tag','s','R','W','m','h','dt','all_peak_ppm','out_peak_ppm','in_peak_ppm','all_phase_end','out_phase_end','in_phase_end','all_rms','out_rms','rms_fraction','out_ring','out_trend']
 print(' '.join(fields))
 for a in sorted(selection,key=lambda a: (a['tag'],a['s'],a['R'],a['h'],a['dt'])):
  print(' '.join(str(a[k]) if isinstance(a[k],str) else f'{a[k]:.5g}' for k in fields))
main=[a for a in records if a['win']=='main']
nom=lambda a:(a['R'],a['W'],a['m'],a['h'],a['dt'])==(160,40,145,4,.125)
table([a for a in main if nom(a)])
table([a for a in main if not nom(a)])
print('max ref phase error rad, closure µrad, peak ppm closure',*[np.nanmax([a[k] for a in main]) for k in ('bg','closure','ppm_closure')])
