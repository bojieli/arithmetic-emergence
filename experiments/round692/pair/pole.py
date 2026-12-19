from static import *
s=Path('../../round609/commuting/poles.py').read_text().split(' pin=')[0]
s=s.replace('label,mode,N,L=job','''label,h,N,L,Q=job
 setpair(label);weights=E.weights''').replace("f'{label}_{mode}_{N}_500.npz'","f'{label}_{h}_{N}_{Q:.5f}.npz'").replace(' h=.5;d=', ' d=')
s=s.replace('-1.5*X[:,1:3]-r[:,None,None]*np.gradient(X[:,1:3],h,axis=0)','X[:,1:3]')
s=s.replace('  return 1/(v@x)','''  if save:
   Z=(x.reshape(L,d)@T.T).reshape(L,2*N+1,n)
   Z[:,1:]*=np.sqrt(2)
   side=np.array([f-z.imag for f,m,V in F])
   flux=[];action=[]
   for k,(f,m,V) in enumerate(F):
    a=f+1j*z
    p=a*a-m
    kk=np.where(p.real>0,np.sign(a.real)*np.sqrt(p),1j*np.sqrt(-p))
    flux.append(np.sum(np.imag(np.exp(2j*np.arcsin(h*kk/2)))*abs((W*Z[-1,k])@V.conj())**2)/h)
    action.append(h*np.sum(weights*abs(Z[:,k])**2)*side[k])
   flux=np.array(flux);action=np.array(action)
   print('pole',job,w,z,'balance',-flux.sum()/(2*action.sum()),'action1',action[1]/action.sum(),'k3 fraction',flux[5]/flux.sum(),'fluxes',np.round(-flux/(2*action.sum()),13),flush=True)
   return z
  return 1/(v@x)''')
exec(s+'''
 save=False
 for off in [-.0004]:
  try:
   z=newton(fun,.000001+1j*(2*w+off),x1=.0000015+1j*(2*w+off),tol=1e-11,maxiter=12)
   save=True;fun(z);save=False
  except Exception as e:print('fail',str(e)[:100],flush=True)
''')
if __name__=='__main__':
 for law in ['b','s']:solve_pole((law,.5,4,360,10.759013))
