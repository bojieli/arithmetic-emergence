import numpy as np
from scipy.signal import find_peaks
for p in ['1.0','1.2']:
    a,b=[np.load(f's{p}_{l}.npz')['I'] for l in [.05,-.05]]
    for tag,x in [('odd',(a-b)/.1),('even',(a+b-2*a[0])/.005)]:
        A=4/len(x)*abs(np.fft.rfft((x-x.mean())*np.hanning(len(x)),65536))
        O=np.fft.rfftfreq(65536,.4)*2*np.pi
        k=find_peaks(A)[0]
        peak=k[np.argsort(-A[k])[:9]]
        print(p,tag,np.c_[O[peak],A[peak]])
