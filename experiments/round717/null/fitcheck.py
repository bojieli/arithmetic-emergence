from step import *
rows=values()
for dt in [.025,.05]:
 for key in 'abcd':
  p=Path(f"fit_{key}_{str(dt)[1:]}.npz")
  if not p.exists():continue
  r=rows[key,dt];truth=1e12*np.array([r[1][2],r[2][2]])
  print(key,dt,'target',truth.round(4))
  for name,z in np.load(p).items():
   radial=z[:,0].real*1e12;central=z[:,1].real*1e12
   print(name,'radial',radial.round(3),'central',central.round(3),'err %',((radial/truth-1)*100).round(3),'imag',np.round(z[:,0].imag*1e12,3))
