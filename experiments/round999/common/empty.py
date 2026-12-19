from pathlib import Path
import sys,numpy as np
sys.argv=['','empty','1',sys.argv[1],'2184','1','1']
code=Path('shell.py').read_text().replace("q={'weak':'l','mixed':'m','pure':'p'}[tag]","q='l'")
exec(code)
d=out['1.0']/.0031655
p=np.load('drive.npz')['b'][:len(d)]
print('free waveform step',dt,'center integrated in microtime',d.sum()*3165.5,'max and RMS waveform difference',max(abs(p-d)),np.mean((p-d)**2)**.5,'max late',max(abs(d[2096:2177])))
