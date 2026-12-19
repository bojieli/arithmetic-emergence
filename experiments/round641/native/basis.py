from pathlib import Path
exec(Path('blind.py').read_text().split("\nexec(s)")[0])
s=s[:s.index('  coeff=[]')]+"""
  dx,dp=(x0*r[None,:,None,None]@P.conj().T/5).transpose(0,1,3,2)
  c=np.sum(yy*(dp+dd[None,:,None]*dx))/den
  rad=r*np.exp(-r*r/288)
  vb=np.stack([np.einsum('ijk,i,j->kj',yy,rad,dd),.4*np.einsum('ijk,i->kj',yy,rad)])@P.conj()/5/den
  coeff=np.r_[c,vb.ravel()]
"""+s[s.index('  i=np.argmin'):]
s=s.replace('blind_','basis_').replace('abs(np.array(coeff))','abs(c)')
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,[(0,.05,1,150,o) for o in [1,0]]))
