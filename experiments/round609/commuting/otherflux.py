from pathlib import Path
s=Path('nativeflux.py').read_text().replace("\nexec(s+","\nexec(s.replace('u[:,1:3]=X[:,1:3];u[:,2]*=-1','u[:,3]=np.sqrt(np.sum(X[:,1:3]**2*weights,axis=(1,2)))[:,None]')+").replace('start=2*w-.002','start=.45021 if pure else .448658').replace('for f in [0,1,2]','for f in [0,1]')
exec(s)
