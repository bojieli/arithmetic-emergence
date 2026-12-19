from basic import *
# W-flat localized orientation on one W site, other sites exactly zero.
r=.5*M[0,0]
def orbit1(t,y):return [y[1],-r*y[0]**3,y[3],r*.5*y[0]**2*y[2],y[5],r*.5*y[0]**2*y[4]]
def half(t,y):return y[0]
half.terminal=True
quarter=solve_ivp(orbit1,[0,100],[1,0,1,0,0,1],events=half,atol=1e-14,rtol=1e-12,method='DOP853')
T=4*quarter.t[-1]
f=solve_ivp(orbit1,[0,T],[1,0,1,0,0,1],atol=1e-14,rtol=1e-12,method='DOP853')
print('W-localized crossing unit amplitude, energy/site',M[0,0]/40)
print('period',T,'growth',np.log(max(abs(np.linalg.eigvals(f.y[2:,-1].reshape(2,2)))))/T,'singlet return',f.y[:2,-1])
# Compare impulse and twice-integrated contraction identities
for j in (1,2):
 T,F=orbit(j,.06)
 def free(t,y):
    x=y[:5]
    ell=np.mean((x-np.roll(x,1))**2*(x+np.roll(x,1)))/16
    return np.r_[y[5:10],-force(x),ell,t*ell]
 h=solve_ivp(free,[0,T],np.r_[F(0),np.zeros(7)],atol=1e-14,rtol=1e-12,method='DOP853')
 z=h.y[:,-1]
 print('j, minimum, velocity and displacement sum-rule errors',j,h.y[:5].min(),z[5:10].mean()+z[-2],z[:5].mean()-1+T*z[-2]-z[-1])
