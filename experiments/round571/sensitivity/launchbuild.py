from pathlib import Path
s=Path('discrete.py').read_text().split('if __name__')[0]
s=s.replace('def setup(dt','def setup(dt,c0,cc').replace(' Q=w*',' init=U.copy();w0=w\n Q=w*')
s=s.replace(' pin=round',' G=sp.diags(np.broadcast_to(np.where(F==0,c0*c0,cc*cc),U.shape).ravel())@G\n pin=round')
s=s.replace('return U,w,G,(B+A-Jg).tocsc(),F,W,r','return U,w,G,(B+A-Jg).tocsc(),F,W,r,init,w0')
u=Path('modified.py').read_text().split('from discrete import *')[1].split("if __name__")[0]
u=u.replace('def calc(dt):','def calc(dt,eps,mode):').replace('W,r=setup(dt)','W,r,U0,w0=setup(dt,1+eps*(mode==0),1+eps*(mode==1))')
u=u.replace(" out=[[0,static[0],0,static[1],0]]",''' du=(U0-U).ravel()
 Bt=np.zeros((2*N+1,2*N+1))
 for j in range(1,N+1):
  Bt[2*j,2*j-1]=j;Bt[2*j-1,2*j]=-j
 Bt=sp.kron(sp.eye(L),sp.kron(sp.csr_matrix(Bt),sp.eye(n))).tocsc()
 ip0=(B-w0*Bt)@U0.ravel()
 dQ=2*np.sum(W*q.repeat(n,axis=2).repeat(L,axis=0).ravel()*U.ravel()*du)-np.sum(W*(Bt@U.ravel())*ip0)
 dW=dQ/(den+2*np.sum(W*q.repeat(n,axis=2).repeat(L,axis=0).ravel()*U.ravel()*Zeq.ravel()))
 out=[[0,w/w0,dW/w0]]''').replace(' lam,Z=eigs',' Zeq=Z\n lam,Z=eigs')
u=u.replace('  amp=[-2*phase*((W*v.conj())@q.ravel())/(w*den) for q in (b0,b1)]','  amp=[-2*phase*z*((W*v.conj())@(ip0+z*(I@du)-2*(B@du)))/(w0*den)]').replace('amp[0].imag,amp[1].real,amp[1].imag','amp[0].imag').replace('modified_{dt}','launch_{dt}_{mode}_{eps}')
s+=u+'''
if __name__=='__main__':
 for dt,mode in ((.05,0),(.025,0),(.05,1),(.05,0)):
  for sign in [-1,1]:
   calc(dt,sign*1e-6,mode)
'''
s=s.replace('(.05,1),(.05,0)','(.05,1)')
Path('launch.py').write_text(s)
