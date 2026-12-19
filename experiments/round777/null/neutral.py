from cell import *
rng=np.random.default_rng(777)
s=rng.choice([-1.,1.],N)
def F(x):
    return x*graph(x*x)/2
def DF(x,y):
    return y*graph(x*x)/2+x*graph(x*y)
def rms(x):return np.mean(x*x)**.5
z=np.linspace(-2000,2000,L)
rho=1-c*.8879636367810232/np.hypot(500,z)
X=rho[:,None]*s
delta=(np.exp(-(z/600)**2)*np.cos(.035*z))[:,None]*s
y=rng.normal(size=(L,N))
print('force full and tangent, massive tangent error',rms(F(X+.1*delta)),rms(DF(X,delta)),rms(DF(X,y)-rho[:,None]**2*s*graph(s*y)))
for e in [.01,.001,.0001]:
 print('FD eps tangent error',e,rms((F(X+e*y)-F(X-e*y))/(2*e)-DF(X,y)))
# Direct subtracted wave test in one dimension along chord with a fixed external
# source supporting the static profile. Scalar speed c, Dirichlet perturbation ends.
if __name__=='__main__':
 # graph annihilates sign-aligned fields, so the neutral update is scalar
 # replace dense matrix grid by the exact reduced update after DF and F checks
 def pulse(lens):
    z=np.arange(-2000,2001,2.)
    bg=1-lens*c*.8879636367810232/np.hypot(500,z)
    def pkt(t):
        u=z+500-c*t
        return .01*np.exp(-(u/100)**2)*np.cos(.06*u)
    old=bg+pkt(-1);a=bg+pkt(0);trace=[]
    for i in range(1700):
        new=2*a-old
        new[1:-1]+=c**2*(np.diff(a,2)-np.diff(bg,2))/4
        new[[0,-1]]=bg[[0,-1]]
        old,a=a,new
        trace.append(a[1250]-bg[1250])
    return np.array(trace)
 v,w=pulse(0),pulse(1)
 print('peak samples, max difference, relative rms',np.argmax(v),np.argmax(w),abs(v-w).max(),rms(v-w)/rms(v))
