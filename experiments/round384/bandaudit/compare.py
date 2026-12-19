import re, numpy as np
from pathlib import Path
s=Path('results.txt').read_text()
t=Path('source.txt').read_text()
fine={k:(np.fromstring(xx,sep=' '),float(e)) for k,xx,e in re.findall(r'(t\d_\S+) S .*? vacuum shares \[([^\]]*)\] total (\S+)',s)}
coarse={k:(np.fromstring(xx,sep=' '),float(e)) for k,e,xx in re.findall(r'(t\d_\S+)\.raw sum (\S+) shares \[([^\]]*)\]',t)}
assert fine.keys()==coarse.keys() and len(fine)==24
smax=emax=0
for k,(x,e) in fine.items():
 y,f=coarse[k]
 assert len(x)==len(y)==5
 smax=max(smax,max(abs(x-y)))
 emax=max(emax,abs(e/f-1))
print(len(fine),'snapshots',smax,'max absolute share difference',emax,'max relative energy difference')
assert smax<5.1e-7 and emax<1e-10
