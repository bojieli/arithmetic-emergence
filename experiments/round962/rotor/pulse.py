from same import *
# Representative scalar corrector check, every internal label.
H=c*c
m=10000
A=T[w[:m]]
chi=np.cumsum(H/A-1,axis=0)
chi=np.r_[np.zeros((1,125)),chi]
chi-= (chi.min(0)+chi.max(0))/2
print('largest corrector',abs(chi).max())
M=(4*np.eye(N)-np.eye(N)[ids[:,1:]].sum(1))/8
def bump(x,d):
    u=np.clip(x,-1,1)
    q=(1-u*u)
    if d==0:return q**6
    if d==1:return -12*u*q**5
    if d==2:return 12*q**4*(11*u*u-1)
def acc(x):return H*bump(x,2)
for n in [64,128,256,512,1024,2048]:
    h=1/n
    vals=[]
    for phase in np.linspace(0,m-2*n-10,9).astype(int):
        g=chi[phase:phase+2*n+5]
        b=A[phase:phase+2*n+4]
        x=h*np.arange(-n-2,n+3)[:,None]
        u=1+bump(x,0)+h*g*bump(x,1)
        edge=(u[1:]-u[:-1])/h*np.sqrt(b)-H*bump(x[:-1]+.5*h,1)/np.sqrt(b)
        v=-c*(bump(x,1)+h*g*bump(x,2))
        flux=(v[1:]-v[:-1])/h*np.sqrt(b)+c*H*bump(x[:-1]+.5*h,2)/np.sqrt(b)
        f=.5*u*((u*u)@M)
        # acceleration includes hχ u_xtt/h^0
        y=np.clip(x,-1,1)
        d3=12*(22*y*(1-y*y)**4-8*y*(11*y*y-1)*(1-y*y)**3)
        accres=(H*(bump(x,2)+h*g*d3)+f)[1:-1]-H*np.diff(bump(x[:-1]+.5*h,1),axis=0)/h
        vals.append([np.sqrt(h*np.sum(t*t)/125) for t in [edge,flux,accres]])
    print(h,*np.max(vals,axis=0))
