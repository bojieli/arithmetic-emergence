from predict import *
from edge import *
body=Path('../../round1039/adiabatic/radiative.py').read_text().split('if __name__')[0]
body=body.replace('    def solve(om):','''    X=A.copy();X[:,0]-=1
    x=X.ravel()
    rr=np.repeat(r,d)
    v=-w*(J@x);acc=-w*(J@v)
    unit=np.zeros_like(X);unit[:,0]=1
    D1=H@unit.ravel()
    dr=CubicSpline(np.r_[-r[:3][::-1],r],np.concatenate([X[:3][::-1],X]))(r,1)
    scale=x+rr*dr.ravel()
    def solve(om):
''')
body=body.replace('        v=sp.linalg.spsolve(D,f,permc_spec=\'NATURAL\').reshape(A.shape)/r[:,None,None]', '''        b=np.sin(om*rr)/(om*rr)-1
        f=rr*(om**2*(scale+rr**2*acc)-.5j*om**3*rr**2*v-b*D1)
        z=sp.linalg.spsolve(D,f,permc_spec='NATURAL').reshape(A.shape)/r[:,None,None]''').replace('dp,dy=read(v)','dp,dy=read(z)').replace('-1j*om*dy-1','-1j*om*dy')
exec(body)
if __name__=='__main__':
  for q in sys.argv[1:]:
    f=matrix(q)
    for n,eta,count in [(25600,.000325,48),(12800,.00065,48)]:
        a=[]
        for i in range(count+1):
            om=2*np.pi*i/n+1j*eta
            x=f(om)
            print(q,n,eta,i,*np.stack([x.real,x.imag],1).ravel(),flush=True)
            a.append(x)
        np.savez(f'norm_{q}_{n}.npz',fr=a,n=n,eta=eta)
