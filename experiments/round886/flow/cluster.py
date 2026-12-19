from check import *
def limit():
    seen=set();cells=[]
    for x in balanced[:,0]:
        if x in seen:continue
        a=[]
        for _ in range(5):
            seen.add(x)
            a.append(x)
            x=idx[0,x]
        cells.append(a)
    return (c*c/T[np.array(cells)]-1).mean(axis=1)
def integrated(s):
    n=len(s)
    start=np.cumsum(s,axis=0)/n
    z=start-.5*s/n
    z-=z.mean(0)
    return np.mean(z*(z@M))+np.mean(s*(s@M))/(12*n*n)
s=limit()
assert len(s)==25 and abs(s.mean(0)).max()<1e-12
for L in [250,500,1000,2000,4000,8000,None]:
    if L is None:
        E=period**2*integrated(s)
    else:
        y=np.cumsum(c*c/T[cluster(L//125)]-1,axis=0)/L
        y-=y.mean(0)
        E=period**2*np.mean(y*(y@M))
    g=m_max*period**2/bmin/(4*np.pi**2 if L==None else (2*L*np.sin(np.pi/L))**2)
    bound=E/(1+g)
    print('L tE lower bias min lag',L,E,np.sqrt(1+bound/c**2)-1,1-np.sqrt((c*c-(2*m_max-1)*E)/(c*c+bound)))
