from pathlib import Path
s=Path('../../round641/native/pencil.py').read_text().split('\nif __name__')[0]
s=s[:s.index(' global family')]+'''
 w,h,R,N,ratio=job
 odd=0;family=2
 data=np.load(f'core_{w}_{h}_{R}.npz')
 r=data['r'];X=data['A']
'''+s[s.index(' A={j:'):]
s=s.replace('N=4;L=len(r)','L=len(r)').replace('b=(2*np.sin(f*dt/2)/dt)**2','b=f**2')
s=s[:s.index(' g=np.random.default_rng(620)')]+'''
 m1=.4156269377774534;m2=.81765014
 intro=[(2,2*w-m2+ratio*(m1-w))]
'''+s[s.index(' for mode,om in intro:'):]
s=s.replace('if mode==2 and not odd:','if False:').replace('1j*om+(2.4e-5 if odd else 5e-6)','1j*om+2e-7')
s=s[:s.index('  dd=np.sinh')]+'''
  dd=z-1j*jj*w
  i=np.searchsorted(r,0.7*R)
  F=np.zeros(len(jj))
  for delta,weight in [(1,4/3),(2,-1/12)]:
   F+=weight*np.sum(np.imag(xx[i-delta:i].conj()*xx[i:i+delta]),axis=(0,2))/h
  S=-dd.imag*np.sum(abs(xx[:i])**2,axis=(0,2))*h
  P=8*np.pi/25*(-dd.imag)*F
  res=1+F.sum()/(2*z.real*S.sum())
  print('pole',job,z,'ratio',(m2-2*w+z.imag)/(m1-w),'j',jj[P.argmax()],'frac',P.max()/P.sum(),'bal',res,flush=True)
  np.savez_compressed(f'pole_{w}_{h}_{R}_{N}_{ratio}.npz',z=z,S=S,F=F,P=P,r=r,x=xx[:,2+N],res=res)
'''
s=s.replace("for j in jj}","for j in A}")
s=s.replace("g=sum(A[t]*A[i-j-t] for t in A if i-j-t in A)@","g=sum((A[t]*A[i-j-t] for t in A if i-j-t in A),np.zeros_like(A[0],dtype=complex))@")
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(i/1000,1,500,4,2.9) for i in range(407,415) if Path(f'core_{i/1000}_1_500.npz').exists()]))
