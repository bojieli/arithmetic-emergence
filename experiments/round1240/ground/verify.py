from born import *
sol=solve()
r,w,f,g=field(sol,1.)
a,b,u=f
d,N,H=coeff(f)
for ang in [(0,0),(.7,.3),(2.109,4.03)]:
 def sum_phase(dic):
  z=sum(A*np.exp(-1j*np.dot(k,ang)) for k,A in dic.items())
  assert abs(z.imag).max()<1e-14
  return z.real
 x=sum_phase(d)
 E=.5*(1+x)*(((1+x)**2)@M)-x@M-sum_phase(N)-sum_phase(H)
 print(ang,'absolute force residual',abs(E).max())
 assert abs(E).max()<1e-13
k,v=np.genfromtxt('launch.csv',delimiter=',',names=True)[0],np.genfromtxt('mesh.csv',delimiter=',',names=True)[-1]
assert max(abs(k['virial']),abs(k['source']*.5-k['neutral']),abs(k['norm0']-k['norm1']))<1e-10
assert v['error']<1e-9
data=np.loadtxt('profile.txt');q=data[:,0]
assert np.max(abs(profile(sol,q)-data[:,[2,3,1]].T))<1e-12
assert abs(data[-1,1]*data[-1,0]-np.loadtxt('params.txt')[2])<1e-13
print('profile checks passed')
