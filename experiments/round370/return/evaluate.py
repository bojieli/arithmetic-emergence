import numpy as np
from pathlib import Path
ref=np.loadtxt('period_720.txt')
assert ref.shape[1]==31
def measures(a):
 return np.column_stack([a[:,16],a[:,21]/a[0,11],a[:,30]/a[0,11]])
def first(t,w):return t[w][0] if any(w) else -1
def score(p):
 a=np.loadtxt(p)[:len(ref)]
 assert np.array_equal(ref[:,0],a[:,0])
 y=measures(a);dif=y-measures(ref);t=a[:,0]
 gate=t>=300
 err=np.sqrt(np.mean(dif[gate]**2,0))
 print(p.stem,'onset',first(t,abs(dif[:,0])>.001),first(t,abs(dif[:,1])>.005),'RMS',*np.round(err,7),'budget',round(np.max(abs((a[:,11]+a[:,12])/a[0,11]-1)),7),'final',*np.round(y[-1],6))
 return err
scores={p.stem:score(p) for p in sorted(Path('.').glob('*_*.txt')) if p.stem.split('_')[0] in ['radial','period','pinned','fine']}
for n in ['290','400']:
 print(n,'improvement',scores['pinned_'+n]/scores['radial_'+n])
