from source import *
for p in sorted(Path('.').glob('terms*.npz')):
 a=np.load(p);r=a['r'];k=a['z'].imag;f=a['f'];F=a['F']
 i=np.searchsorted(r,.7*r[-1])
 s=np.sin(k*r[:i])/k
 def amp(x):return x[...,:i]@s
 t1,t2,t3=[amp(a[t]) for t in ['t1','t2','t3']]
 g=amp(f)
 ref=np.sqrt(abs(F[4]/(25*k)))
 print(p.stem,'ref %.7g Green %.7g ratio %.7g'%(ref,abs(g.sum()),abs(g.sum())/ref))
 print(' channels',np.round(g/t3,6))
 print(' t1,t2,sum,exact',np.round(np.array([t1,t2,t1+t2+t3,g.sum()])/t3,6))
