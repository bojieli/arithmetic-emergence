# R441 multiper autocorrelation, FFT implementation for paired real traces.
from scipy.signal import correlate,find_peaks,detrend
import numpy as np,glob
def scan(name,y,step=.5):
 y=detrend(y)
 ac=correlate(y,y,method='fft')[len(y)-1:]/(y@y)
 p=find_peaks(ac[2:len(y)//2],height=.3)[0]+2
 print(name,'  '.join(f'{k*step:g} ({ac[k]:.3f}, {len(y)/k:.2f} periods)' for k in sorted(p,key=lambda j:-ac[j])[:4]) if len(p) else 'none')
for f in sorted(glob.glob('cal*.npz')):
 d=np.load(f)
 for k in d.files:
    z=d[k][:,800:8401]
    scan(f+' '+k,np.log(abs(z[1]/z[0])))
for f in sorted(glob.glob('weak*.npz')):
 d=np.load(f)
 for k in ('cent','peak'):
    scan(f+' '+k,(d[k]-d['e150'])[440:7001])
for f in sorted(glob.glob('*_80_*.npz')):
 if f.startswith('rest'):continue
 d=np.load(f)
 scan(f+' asymmetry',(d['cent']-d['e150'])[-4001:])
