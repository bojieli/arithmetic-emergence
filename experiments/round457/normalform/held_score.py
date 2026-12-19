from pathlib import Path
import numpy as np
profiles=['w0.407','w0.4085','w0.4089','w0.41','w0.412','w0.414']
freeze=Path('freeze.py').read_text().replace("['1.0','w0.391000','w0.388200','1.2']","profiles").replace("h,250,h","h,700,h").replace("[.25,.125]","[.25]")
exec(Path('shift.py').read_text().replace("open('freeze.py').read()", "freeze"))
for name in profiles+["fine0.407","fine0.4089","fine0.414"]:
    d=np.load(name+'.npz')
    x=d['Q']
    q=np.abs(np.fft.rfft((x-x.mean())*np.hanning(len(x)),131072))
    k=q.argmax()
    print(name, 'obs T %.4f dQ %.5f dI %.6g'%(131072*.4/k,np.ptp(x),np.ptp(d['I'])))
