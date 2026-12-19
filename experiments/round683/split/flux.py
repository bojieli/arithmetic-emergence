import numpy as np
from pathlib import Path
def load(name):
 d=Path(name+'.txt').read_text().splitlines()
 return np.array([np.fromstring(r,sep=' ') for r in d[1:] if len(r.split())==11 and r.split()[1]=='120' and float(r.split()[0])%10==0])
data={k:load(k) for k in ['sponge','exact','local','dt','big','fixed']}
print('Times 500-unit cadence, subset of R654 convention')
for name,a in data.items():
 t=a[:,0];sub=(t%500==0)&(t>=30000)&(t<=40000)
 if t[-1]<40000:continue
 print(name,'E50 E100 E150 medians',np.round(np.median(a[sub,6:9],axis=0),7))
print('Intervals left inclusive right exclusive at cadence 10')
for l,r in ((0,1500),(1500,5000),(5000,10000),(10000,20000),(20000,30000),(30000,40000)):
 print(l,r)
 for name,b in [('sponge','exact'),('local','exact'),('dt','exact'),('big','dt'),('fixed','dt'),('big','fixed')]:
  a,z=data[name],data[b]
  if min(a[-1,0],z[-1,0])<r:continue
  n=min(len(a),len(z));tt=a[:n,0];m=(tt>=l)&(tt<r)
  x=(a[:n]-z[:n])[m]
  print(name,b,'ΔA, Δμ, ΔE100, rms E100, rms A',*[f'{v:.6g}' for v in (x[:,5].mean(),x[:,9].mean(),x[:,7].mean(),np.sqrt((x[:,7]**2).mean()),np.sqrt((x[:,5]**2).mean()))])
