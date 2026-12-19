from pathlib import Path
s=Path('resonance.py').read_text().split(' z0=')[0]
exec(s+'''
 for period in [695,694,697,698,700,703,705,710]:
  count=0
  z0=2j*np.pi/period
  try:
   z=newton(fun,z0,x1=z0*1.0001,tol=1e-10,maxiter=20)
   res=2e-8/(fun(z+1e-8)-fun(z-1e-8))
   print(label,alt,N,L,period,z,2*np.pi/z.imag,w/z.imag,res,count,flush=True)
  except Exception as e:print(e)
''')
run((0,1,3,300))
