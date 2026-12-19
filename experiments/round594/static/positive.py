from pathlib import Path
s=Path('resonance.py').read_text().split(' z0=')[0].replace('  return 1/(v@x)','''  if save:
   y=x.reshape(X.shape)
   mass=(abs(y)**2*weights).sum(axis=(0,2));mass[1:]*=2
   print(label,alt,N,L,w,z,2*np.pi/z.imag,w/z.imag,count,'mass',np.round(mass/mass.sum(),5),flush=True)
  return 1/(v@x)''')
exec(s+'''
 save=False
 z0=.00010+1j*.00905
 z=newton(fun,z0,x1=z0*1.0001,tol=1e-11,maxiter=20)
 save=True
 fun(z)
''')
if __name__=='__main__':
 for N,L in [(3,300),(4,500),(5,300),(4,300)]:run((0,1,N,L))
