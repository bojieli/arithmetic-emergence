import numpy as np
from pathlib import Path
t=np.arange(3585)
active=abs(t-1820)<=1440
for q in ['l','m','p','414']:
 def load(folder):return np.stack([np.load(Path(folder)/f'{q}_2880_{s}.npz')['e'] for s in [1,-1]])*1e6
 a=load('../../round1047/longer')
 b=load('.')
 def rms(x):return np.mean(x[:,active]**2,(0,1))**.5
 print(q,'raw/corrected rms',rms(a),rms(b),'diff',rms(b-a),'pass',abs(rms(b)[1]-rms(a)[1])<10,'late',b[:,3469:3550].mean(1))
exec(Path('spread.py').read_text())
