from screen import *
from scipy.optimize import brentq
mode,f=sys.argv[1],float(sys.argv[2])
def printline(G,t,l):
    q=b.summary(G,t)
    q['dj']=dj(G,t)
    q['index'],q['fixedJ']=inertia(G,t)
    print(l,b.fmt(q),flush=True)
def dj(G,t):
    v=np.hstack([np.zeros_like(t['Y']),G.w[:,None]*t['u']]).ravel()
    w=t['w']
    return t['J']/w+4*w*w/5*(v@b.splu(b.sparse_hessian(G,t['Y'],t['u'],w)).solve(v))
def resize(G,t,A):
    r=G.r
    def extend(x):
        right=1 if x=='Y' else 0
        ans=np.array([np.interp(A.r,r,v,right=right) for v in t[x].T]).T
        if x=='Y':
            mask=A.r>r[-1]
            ans[mask]=1+(t[x][-1]-1)*r[-1]/A.r[mask,None]*np.exp(-f*MU*(A.r[mask,None]-r[-1]))
        return ans
    configure(A,f*MU,mode)
    return b.newton(A,extend('Y'),extend('u'),w=t['w'],tol=1e-12)
def solve(G,stored,w):
    t=min(stored,key=lambda t:abs(t['w']-w))
    if abs(t['w']-w)<1e-13:return t
    q=b.newton(G,t['Y'],t['u'],w=w,tol=1e-12)
    if q is None or np.abs(q['u']).max()<1e-4 or np.abs(t['u']-q['u']).max()>.4*np.abs(t['u']).max():
        assert abs(w-t['w'])>1e-8
        solve(G,stored,(w+t['w'])/2)
        return solve(G,stored,w)
    stored.append(q)
    return q
def tests(G,stored):
    def s(w):return solve(G,stored,w)
    if f==0:
        t=s(.394592)
        t=b.newton(G,t['Y'],t['u'],J=38.395782,tol=1e-12)
        printline(G,t,'control')
        return
    def binding(w):return 1-s(w)['E']/(b.m*s(w)['J'])
    lo,hi,upper=(.38,.395,.409) if f==1 else (.411,.4135,.4153)
    root=brentq(binding,lo,hi,xtol=1e-10)
    turn=brentq(lambda w:dj(G,s(w)),hi,upper,xtol=1e-10)
    for l,w in [('bound',root),('turn',turn),('below',(turn+root)/2),('above',(turn+upper)/2)]:
        printline(G,s(w),l)
        if l=='bound':np.savez(f'{mode}-{f}-{G.R}-{G.h}.npz',r=G.r,**s(w))
G=b.Grid(3,200,.25)
configure(G,0,mode)
Y,u=b.guess(G,112.47,5)
t=b.newton(G,Y.clip(.05),u,J=112.47)
t=solve(G,[t],.3)
for mu in np.linspace(0,f*MU,25)[1:]:
    configure(G,mu,mode);t=b.newton(G,t['Y'],t['u'],w=.3)
pool=[t]
for w in np.arange(.305,.396,.005):solve(G,pool,w)
if f==.5:
    for w in np.arange(.3975,.4121,.0025):solve(G,pool,w)
    t=solve(G,pool,.412)
    G2=b.Grid(3,400,.25);pool=[resize(G,t,G2)];G=G2
tests(G,pool)
for R,h in [(G.R*2,.25),(G.R,.125),(G.R,.0625)]:
    A=b.Grid(3,R,h)
    ts=[resize(G,min(pool,key=lambda t:abs(t['w']-w)),A) for w in ((.38,.4,.409) if f==1 else (.411,.414,.415) if f==.5 else (.394592,))]
    tests(A,ts)
