from pathlib import Path
s=Path('pencil.py').read_text().split("\nif __name__")[0]
s=s[:s.index(' intro=')]+'''
 if family==2:intro=[(2,.01187)]
 elif odd:intro=[(0,.39459),(0,.406)]
 else:intro=[(2,.034)]
'''+s[s.index(' for mode,om in intro:'):]
s=s.replace('if mode==2 and not odd:','if mode==2 and not odd and om>.1:').replace('1j*om+(2.4e-5 if odd else 5e-6)','1j*om+(1e-5 if family==0 else 1e-7)')
s=s[:s.index('  name=f')]+'''
  i=np.searchsorted(r,100)
  F=np.zeros(len(jj))
  for delta,weight in [(1,4/3),(2,-1/12)]:
   F+=weight*np.sum(np.imag(xx[i-delta:i].conj()*xx[i:i+delta]),axis=(0,2))/h
  S=-dd.imag*np.sum(abs(xx[:i])**2,axis=(0,2))*h
  print('mode',job,om,z,'coef',abs(coeff[-1]),'S',S.sum(),'F',F.sum(),'resid',1+F.sum()/(2*z.real*S.sum()),'j',jj[np.argmax(abs(F))],'Pfr',max(power)/power.sum(),'P',power.sum(),flush=True)
'''
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(0,.05,1,150,o) for o in [1,0]]+[(2,dt,h,R,0) for dt in [.05,.025] for h,R in [(1,395),(.5,350)]]))
