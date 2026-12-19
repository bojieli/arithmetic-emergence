from pathlib import Path
s=Path('launch4.py').read_text()
s=s.replace("exec(compile(Path('polelaunch.py').read_text()[pos:],'launch4','exec'))","")
exec(s)
t=Path('polelaunch.py').read_text()[pos:]
t=t[:t.index(" z=newton")]+"""
 vals=[]
 for b in [1,-2]:
  u*=0;u[:,b+N]=r*A[1];u=u.ravel()
  for a in [-.00015,-.00005,-.00001,.000003]:
   for off in [-.0004,0,.0004]:
    try:
     y=a+1j*(guess+off)
     z=newton(fun,y,x1=y+.000001,tol=1e-12,maxiter=15)
     if abs(fun(z))>1e-8 or min([abs(z-c) for c in vals]+[1.])<1e-9:continue
     vals.append(z)
     save=True;x=fun(z);save=False
     print(dt,b,z.real,z.imag,'weights j-2 j0 j1',*[np.linalg.norm(x[:80,j+N])/np.linalg.norm(x[:80]) for j in [-2,0,1]],flush=True)
    except Exception:pass
''')
""".replace('u*=0','u=u.reshape(L,d);u*=0')
exec(t)
label='mixed'
for dt in [.001,.05,.075,.1,.125,.15,.175]:predict(1,-2,-.45377,dt)
