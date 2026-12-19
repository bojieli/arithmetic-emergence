import numpy as np,glob
for f in sorted(glob.glob('*_1000_*.npz')):
 a,b=[np.load(d+f) for d in ('','../../round611/matched/')]
 t=np.arange(200,951)
 freq=lambda d:np.polyfit(t,d['phase'][t],1)[0]
 print(f,(freq(a)/freq(b)-1)*1e6,np.max(abs(a['amp']/b['amp']-1)))
