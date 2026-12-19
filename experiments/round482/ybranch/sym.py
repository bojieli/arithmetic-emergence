from candidate import *
a=(U@c).reshape(5,5)
for exchange in [True,False]:
 for e in [-1,1]:
    xx,yy=(y,x) if exchange else (x,y)
    b=a[e*xx,e*yy]
    if exchange:b=b.conj()*np.exp(2j*np.pi*2*x*y/5)
    p=np.vdot(a,b)/12.5
    print('swap',exchange,e,'overlap',p,'error',np.linalg.norm(b-p*a))
def test(c):
    P=U@c
    F=-np.linalg.pinv(D)@G@abs(P)**2
    Q=-np.linalg.solve(B-4*mu*np.eye(25),H@(P*P))
    angles=np.arange(13)*2*np.pi/13
    t=np.exp(1j*angles)[:,None]
    Y=(t*P).real*2
    Z=F+(t*t*Q).real*2
    # Average V_4 from b1=2Y, b2=2Z+Y², b3=2YZ at each point
    # centered angular fft index
    b1,b2,b3=2*Y,2*Z+Y**2,2*Y*Z
    def J(X):
        return np.fft.ifft(np.stack([dense(2*n)@v for n,v in zip(np.fft.fftfreq(13,1/13),np.fft.fft(X,axis=0))]),axis=0).real
    val=(b2*J(b2)+2*b1*J(b3)).mean()/8-4*mu*np.mean(abs(Q)**2)
    return val
from scipy.linalg import null_space
def modes(c):
    V=null_space(c.conj()[None,:])
    z=np.column_stack([V,1j*V])
    A=U@c;d=U@z
    dg=U.conj().T@(2*(K@abs(A)**2)[:,None]*d+4*A[:,None]*(K@(A.conj()[:,None]*d).real)+2*d.conj()*(L@(A*A))[:,None]+4*A.conj()[:,None]*(L@(A[:,None]*d)))/25
    ham=2*(z.conj().T@dg).real-4*E(c)*np.eye(8)
    print('symmetry error',np.linalg.norm(ham-ham.T))
    J=np.block([[np.zeros((4,4)),np.eye(4)],[-np.eye(4),np.zeros((4,4))]])
    print('eig H',np.linalg.eigvalsh(ham))
    print('eig dyn',np.linalg.eigvals(J@ham/(2*m)))
    h=1e-4
    f=lambda c:E(c/np.linalg.norm(c))
    print('finite diff norm err',np.linalg.norm([(f(c+h*v)+f(c-h*v)-2*f(c))/h**2-ham[i,i] for i,v in enumerate(z.T)]))
for b in [c,np.eye(5,dtype=complex)[0]]:
    print(E(b),test(b));modes(b)
for sign in [1,-1]:
    b=a[y,x].conj()*np.exp(sign*2j*np.pi*2*x*y/5)
    print('swap test',sign, np.vdot(a,b)/12.5, np.linalg.norm(dense(2)@b.ravel()-mu*b.ravel()))
print('translations, D4 orbit')
orbit=[]
for exch in [True,False]:
 for s in [1,-1]:
  for t in [1,-1]:
    xx,yy=(y,x) if exch else (x,y)
    det=s*t*(-1 if exch else 1)
    g=a[s*xx,t*yy]*np.exp(2j*np.pi*2*x*y*s*t/5*exch)
    if det<0:g=g.conj()
    for dx in range(5):
     for dy in range(5):
        b=g[(x+dx)%5,(y+dy)%5]*np.exp(2j*np.pi*2*dx*y/5)
        assert np.linalg.norm(dense(2)@b.ravel()-mu*b.ravel())<1e-12
        z=U.conj().T@b.ravel()/12.5
        assert abs(E(z)-E(c))<1e-12
        if not any(abs(np.vdot(w,z))>1-1e-10 for w in orbit):orbit.append(z)
print('distinct',len(orbit))
